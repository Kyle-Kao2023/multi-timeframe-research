"""
Orderflow analyzer interface and stub implementation.
"""
from datetime import datetime
from typing import Dict, Any, List, Protocol
from src.models.domain import OrderflowBlock


class OrderflowAnalyzer(Protocol):
    """Interface for orderflow analysis."""

    async def analyze(
        self, orderbook: Dict[str, Any], trades: List[Dict[str, Any]], timestamp: datetime
    ) -> OrderflowBlock:
        """Analyze orderbook and trades for orderflow signals."""
        ...


class StubOrderflowAnalyzer:
    """Stub implementation returning dummy orderflow analysis."""

    async def analyze(
        self, orderbook: Dict[str, Any], trades: List[Dict[str, Any]], timestamp: datetime
    ) -> OrderflowBlock:
        """Return dummy orderflow analysis."""
        return OrderflowBlock(
            mlofi=1500.0,  # Market Limit Order Flow Imbalance
            cvd=25000.0,   # Cumulative Volume Delta
            walls=[
                {"price": 50200.0, "size": 100.0, "side": "ask"},
                {"price": 49800.0, "size": 150.0, "side": "bid"}
            ],
            imbalance=0.15,  # 15% bid imbalance
            sweeps=[
                {"price": 50150.0, "size": 50.0, "timestamp": timestamp.isoformat()}
            ],
            ts_snapshot=timestamp
        )
