"""
Execution service: handles dry-run trade execution simulation.
"""
import time
from uuid import uuid4
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    ExecuteDryRunRequest, TradeResult, Fill
)
from src.config.logging import get_logger
from datetime import datetime

logger = get_logger(__name__)


class ExecutionService:
    """Service for trade execution (dry-run)."""

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id

    async def execute_dryrun(
        self, request: ExecuteDryRunRequest
    ) -> TradeResult:
        """Execute trade in dry-run simulator."""
        start_time = time.time()

        # TODO: Fetch proposal from DB
        # For now, simulate execution

        # Simulate fill
        fill = Fill(
            price=50000.0,
            quantity=0.1,
            slippage=5.0,  # $5 slippage
            fee=2.5,       # $2.5 fee
            timestamp=datetime.utcnow()
        )

        # Simulate exit
        exit_fill = Fill(
            price=50500.0,  # Profitable exit
            quantity=0.1,
            slippage=5.0,
            fee=2.5,
            timestamp=datetime.utcnow()
        )

        # Calculate P&L
        entry_cost = (fill.price * fill.quantity) + fill.slippage + fill.fee
        exit_value = (exit_fill.price * exit_fill.quantity) - exit_fill.slippage - exit_fill.fee
        pnl = exit_value - entry_cost
        pnl_pct = (pnl / entry_cost) * 100

        # Simulate MAE/MFE tracking
        mae = -25.0  # Max drawdown during trade
        mfe = 60.0   # Max profit during trade

        # Check violations
        violations = []
        if pnl < -100:
            violations.append("max_loss_exceeded")

        # Calculate equity
        equity_after = request.equity + pnl

        latency_ms = (time.time() - start_time) * 1000

        result = TradeResult(
            result_id=uuid4(),
            proposal_id=request.proposal_id,
            fills=[fill, exit_fill],
            pnl=pnl,
            pnl_pct=pnl_pct,
            mae=mae,
            mfe=mfe,
            violations=violations,
            equity_before=request.equity,
            equity_after=equity_after,
            latency_ms=latency_ms
        )

        # TODO: Persist to DB

        return result
