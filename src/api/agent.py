"""
Agent API endpoints: trade proposal generation.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import ProposeTradesRequest, ProposeTradesResponse
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.services.agent import AgentService

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/propose_trades", response_model=ProposeTradesResponse)
async def propose_trades(
    request: ProposeTradesRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> ProposeTradesResponse:
    """
    Generate trade proposals from agent.
    Fetches policy hints, calls LLM with tools, returns proposals.
    """
    log_request(
        trace_id, "/agent/propose_trades",
        market_state_id=str(request.market_state_id),
        mode=request.mode
    )

    service = AgentService(db, trace_id)
    response = await service.propose_trades(request)

    log_response(
        trace_id, "/agent/propose_trades", "success",
        num_proposals=len(response.proposals),
        tools_used=response.tools_used
    )
    return response
