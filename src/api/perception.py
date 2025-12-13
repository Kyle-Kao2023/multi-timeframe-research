"""
Perception API endpoints: vision parsing + market state building.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import (
    VisionParseJobRequest, VisionParseJobResponse, VisionJobStatus,
    MarketStateRequest, MarketState
)
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.services.perception import PerceptionService

router = APIRouter(prefix="/perception", tags=["perception"])


@router.post("/vision/parse_chart", response_model=VisionParseJobResponse)
async def parse_chart(
    request: VisionParseJobRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> VisionParseJobResponse:
    """
    Parse chart screenshot asynchronously.
    Returns job_id for polling status.
    """
    log_request(trace_id, "/vision/parse_chart", symbol=request.symbol)

    service = PerceptionService(db, trace_id)
    response = await service.parse_chart_async(request)

    log_response(trace_id, "/vision/parse_chart", "success", job_id=response.job_id)
    return response


@router.get("/vision/jobs/{job_id}", response_model=VisionJobStatus)
async def get_vision_job_status(
    job_id: str,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> VisionJobStatus:
    """
    Get status of vision parsing job.
    """
    log_request(trace_id, f"/vision/jobs/{job_id}")

    service = PerceptionService(db, trace_id)
    status = await service.get_vision_job_status(job_id)

    log_response(trace_id, f"/vision/jobs/{job_id}", "success", status=status.status)
    return status


@router.post("/market_state/build", response_model=MarketState)
async def build_market_state(
    request: MarketStateRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> MarketState:
    """
    Build complete market state snapshot.
    Aggregates OHLCV, vision, orderflow, and Kronos data.
    """
    log_request(
        trace_id, "/market_state/build",
        symbol=request.symbol,
        mode=request.mode,
        include_vision=request.include_vision
    )

    service = PerceptionService(db, trace_id)
    market_state = await service.build_market_state(request)

    log_response(
        trace_id, "/market_state/build", "success",
        market_state_id=str(market_state.market_state_id)
    )
    return market_state
