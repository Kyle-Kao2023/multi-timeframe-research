"""
Execution API endpoints: dry-run trade execution.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import ExecuteDryRunRequest, TradeResult
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.services.execution import ExecutionService

router = APIRouter(prefix="/execution", tags=["execution"])


@router.post("/dryrun/execute", response_model=TradeResult)
async def execute_dryrun(
    request: ExecuteDryRunRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> TradeResult:
    """
    Execute trade in dry-run simulator.
    Simulates slippage, fees, liquidation, and tracks MAE/MFE.
    """
    log_request(
        trace_id, "/dryrun/execute",
        proposal_id=str(request.proposal_id),
        equity=request.equity
    )

    service = ExecutionService(db, trace_id)
    result = await service.execute_dryrun(request)

    log_response(
        trace_id, "/dryrun/execute", "success",
        result_id=str(result.result_id),
        pnl=result.pnl,
        violations=len(result.violations)
    )
    return result
