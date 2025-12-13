"""
Market data provider interface and stub implementation.
"""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Any, Protocol


class MarketDataProvider(Protocol):
    """Interface for market data providers."""

    async def get_snapshot(
        self, symbol: str, timestamp: datetime
    ) -> Dict[str, Any]:
        """Get market data snapshot at timestamp."""
        ...

    async def get_history(
        self, symbol: str, timeframe: str, start: datetime, end: datetime
    ) -> List[Dict[str, Any]]:
        """Get historical OHLCV data."""
        ...

    async def get_orderbook(
        self, symbol: str, timestamp: datetime, depth: int = 100
    ) -> Dict[str, Any]:
        """Get L2 orderbook snapshot."""
        ...


class StubMarketDataProvider:
    """Stub implementation returning deterministic dummy data."""

    async def get_snapshot(
        self, symbol: str, timestamp: datetime
    ) -> Dict[str, Any]:
        """Return dummy snapshot."""
        return {
            "symbol": symbol,
            "timestamp": timestamp.isoformat(),
            "price": 50000.0,
            "volume_24h": 1000000.0,
            "bid": 49995.0,
            "ask": 50005.0
        }

    async def get_history(
        self, symbol: str, timeframe: str, start: datetime, end: datetime
    ) -> List[Dict[str, Any]]:
        """Return dummy OHLCV data."""
        # Generate 10 dummy candles
        return [
            {
                "timestamp": start.isoformat(),
                "open": 50000.0 + i * 10,
                "high": 50100.0 + i * 10,
                "low": 49900.0 + i * 10,
                "close": 50050.0 + i * 10,
                "volume": 100.0 + i
            }
            for i in range(10)
        ]

    async def get_orderbook(
        self, symbol: str, timestamp: datetime, depth: int = 100
    ) -> Dict[str, Any]:
        """Return dummy orderbook."""
        return {
            "symbol": symbol,
            "timestamp": timestamp.isoformat(),
            "bids": [[50000.0 - i, 1.0 + i * 0.1] for i in range(depth)],
            "asks": [[50000.0 + i, 1.0 + i * 0.1] for i in range(depth)]
        }
