"""
RL API endpoints: episode evaluation and policy hints.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import (
    EvaluateEpisodeRequest, EvaluateEpisodeResponse,
    PolicyHintsResponse
)
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.services.rl import RLService

router = APIRouter(prefix="/rl", tags=["rl"])


@router.post("/evaluate_episode", response_model=EvaluateEpisodeResponse)
async def evaluate_episode(
    request: EvaluateEpisodeRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> EvaluateEpisodeResponse:
    """
    Evaluate episode and generate reward signal.
    Produces score, tags, and updated policy hints.
    """
    log_request(
        trace_id, "/rl/evaluate_episode",
        episode_id=str(request.episode_id)
    )

    service = RLService(db, trace_id)
    response = await service.evaluate_episode(request)

    log_response(
        trace_id, "/rl/evaluate_episode", "success",
        score=response.reward_signal.score,
        tags=response.reward_signal.tags
    )
    return response


@router.get("/policy_hints", response_model=PolicyHintsResponse)
async def get_policy_hints(
    env_id: str = Query(...),
    profile_id: str = Query(...),
    symbol: str = Query(None),
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> PolicyHintsResponse:
    """
    Get current policy hints for agent.
    Returns hints dict and updated prompt fragment.
    """
    log_request(
        trace_id, "/rl/policy_hints",
        env_id=env_id,
        profile_id=profile_id,
        symbol=symbol
    )

    service = RLService(db, trace_id)
    response = await service.get_policy_hints(env_id, profile_id, symbol)

    log_response(
        trace_id, "/rl/policy_hints", "success",
        version=response.version
    )
    return response
