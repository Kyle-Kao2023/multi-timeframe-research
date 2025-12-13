"""
Replay API endpoints: episode replay for debugging and A/B testing.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import ReplayEpisodeRequest, ReplayEpisodeResponse
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.config.logging import get_logger

router = APIRouter(prefix="/replay", tags=["replay"])
logger = get_logger(__name__)


@router.post("/episode", response_model=ReplayEpisodeResponse)
async def replay_episode(
    request: ReplayEpisodeRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> ReplayEpisodeResponse:
    """
    Replay episode with optional new policy hints or config.
    Reconstructs market state and re-runs agent + execution.
    """
    log_request(
        trace_id, "/replay/episode",
        episode_id=str(request.episode_id),
        new_policy_hint_version=request.new_policy_hint_version
    )

    # TODO: Implement replay logic
    # 1. Fetch original episode
    # 2. Reconstruct market state
    # 3. Re-run agent with new hints/config
    # 4. Re-run execution
    # 5. Compare results

    from uuid import uuid4
    from datetime import datetime
    from src.models.domain import MarketState, TradeProposal, TradeResult

    # Mock response
    response = ReplayEpisodeResponse(
        original_episode_id=request.episode_id,
        reconstructed_market_state=MarketState(
            market_state_id=uuid4(),
            symbol="BTCUSDT",
            ts_market_state=datetime.utcnow(),
            ts_ohlcv_snapshot=datetime.utcnow(),
            mode="observe",
            env_id="test",
            profile_id="test",
            data_version_hash="mock_hash"
        ),
        new_proposal=TradeProposal(
            proposal_id=uuid4(),
            market_state_id=uuid4(),
            side="skip",
            confidence=0.5,
            reasoning="Replayed proposal"
        ),
        new_result=TradeResult(
            result_id=uuid4(),
            proposal_id=uuid4(),
            pnl=0.0,
            pnl_pct=0.0,
            mae=0.0,
            mfe=0.0,
            equity_before=10000.0,
            equity_after=10000.0,
            latency_ms=100.0
        ),
        comparison={"status": "mock"}
    )

    log_response(trace_id, "/replay/episode", "success")
    return response
