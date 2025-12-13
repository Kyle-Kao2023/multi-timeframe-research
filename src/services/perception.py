"""
Perception service: handles vision parsing and market state building.
"""
from datetime import datetime
from uuid import uuid4
import hashlib
import json

from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    VisionParseJobRequest, VisionParseJobResponse, VisionJobStatus,
    MarketStateRequest, MarketState, OHLCVBlock
)
from src.adapters.vision import StubVisionParser
from src.adapters.market_data import StubMarketDataProvider
from src.adapters.kronos import StubKronosModel
from src.adapters.orderflow import StubOrderflowAnalyzer
from src.services.job_manager import get_job_manager
from src.config.logging import get_logger

logger = get_logger(__name__)


class PerceptionService:
    """Service for perception layer operations."""

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id
        self.vision_parser = StubVisionParser()
        self.market_data = StubMarketDataProvider()
        self.kronos = StubKronosModel()
        self.orderflow_analyzer = StubOrderflowAnalyzer()
        self.job_manager = get_job_manager()

    async def parse_chart_async(
        self, request: VisionParseJobRequest
    ) -> VisionParseJobResponse:
        """Start async vision parsing job."""
        job_id = await self.job_manager.create_job(
            job_type="vision_parse",
            input_data=request.model_dump(),
            trace_id=self.trace_id
        )

        # In production, this would trigger background worker
        # For now, we'll simulate by immediately marking as running
        await self.job_manager.update_job_status(job_id, "running")

        # Simulate async processing (in production, worker does this)
        try:
            vision_block = await self.vision_parser.parse_chart(
                request.image_url,
                request.symbol,
                request.ts_snapshot
            )

            await self.job_manager.update_job_status(
                job_id,
                "completed",
                output_data=vision_block.model_dump()
            )
        except Exception as e:
            await self.job_manager.update_job_status(
                job_id,
                "failed",
                error=str(e)
            )

        return VisionParseJobResponse(job_id=job_id, status="pending")

    async def get_vision_job_status(self, job_id: str) -> VisionJobStatus:
        """Get vision job status."""
        job = await self.job_manager.get_job(job_id)
        if not job:
            raise ValueError(f"Job {job_id} not found")

        from src.models.domain import VisionBlock

        vision_block = None
        if job.status == "completed" and job.output_data:
            vision_block = VisionBlock(**job.output_data)

        return VisionJobStatus(
            job_id=job_id,
            status=job.status,
            vision_block=vision_block,
            error=job.error,
            created_at=job.created_at,
            updated_at=job.updated_at
        )

    async def build_market_state(
        self, request: MarketStateRequest
    ) -> MarketState:
        """Build complete market state snapshot."""
        # Fetch multi-timeframe OHLCV
        timeframes = ["1m", "5m", "15m", "1h"]
        ohlcv_blocks = []

        for tf in timeframes:
            history = await self.market_data.get_history(
                request.symbol,
                tf,
                request.ts_market_state,
                request.ts_market_state
            )
            ohlcv_blocks.append(
                OHLCVBlock(
                    timeframe=tf,
                    data=history,
                    ts_start=request.ts_market_state,
                    ts_end=request.ts_market_state
                )
            )

        # Fetch orderflow if requested
        orderflow_block = None
        if request.include_orderflow:
            orderbook = await self.market_data.get_orderbook(
                request.symbol,
                request.ts_market_state
            )
            orderflow_block = await self.orderflow_analyzer.analyze(
                orderbook,
                [],
                request.ts_market_state
            )

        # Fetch vision if requested
        vision_block = None
        if request.include_vision and request.vision_job_id:
            job_status = await self.get_vision_job_status(request.vision_job_id)
            if job_status.status == "completed":
                vision_block = job_status.vision_block

        # Fetch Kronos embedding/prediction
        kronos_block = None
        if request.include_kronos:
            # Use 1h OHLCV for Kronos
            time_series = ohlcv_blocks[3].data if len(ohlcv_blocks) > 3 else []
            kronos_block = await self.kronos.encode_and_predict(
                time_series,
                request.ts_market_state
            )

        # Compute version hash for reproducibility
        state_dict = {
            "symbol": request.symbol,
            "ts": request.ts_market_state.isoformat(),
            "ohlcv": [b.model_dump() for b in ohlcv_blocks],
            "orderflow": orderflow_block.model_dump() if orderflow_block else None,
            "vision": vision_block.model_dump() if vision_block else None,
            "kronos": kronos_block.model_dump() if kronos_block else None
        }
        data_hash = hashlib.sha256(
            json.dumps(state_dict, sort_keys=True).encode()
        ).hexdigest()

        market_state = MarketState(
            market_state_id=uuid4(),
            symbol=request.symbol,
            ts_market_state=request.ts_market_state,
            ts_ohlcv_snapshot=request.ts_market_state,
            ts_orderflow_snapshot=request.ts_market_state if orderflow_block else None,
            ts_vision_snapshot=vision_block.ts_snapshot if vision_block else None,
            mode=request.mode,
            env_id=request.env_id,
            profile_id=request.profile_id,
            ohlcv_blocks=ohlcv_blocks,
            orderflow_block=orderflow_block,
            vision_block=vision_block,
            kronos_block=kronos_block,
            data_version_hash=data_hash,
            model_versions={
                "vision": vision_block.model_version if vision_block else None,
                "kronos": kronos_block.model_version if kronos_block else None
            }
        )

        # TODO: Persist to DB

        return market_state
