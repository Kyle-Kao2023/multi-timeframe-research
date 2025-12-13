"""
Kronos time-series model interface and stub implementation.
"""
from datetime import datetime
from typing import Dict, Any, List, Optional, Protocol
from src.models.domain import KronosBlock


class KronosModel(Protocol):
    """Interface for Kronos time-series encoder/predictor."""

    async def encode(
        self, time_series: List[Dict[str, Any]]
    ) -> List[float]:
        """Encode time series into embedding vector."""
        ...

    async def predict(
        self, time_series: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Generate predictions from time series."""
        ...


class StubKronosModel:
    """Stub implementation returning dummy embeddings and predictions."""

    async def encode(
        self, time_series: List[Dict[str, Any]]
    ) -> List[float]:
        """Return dummy embedding vector."""
        # Return 128-dim embedding
        return [0.1 * i for i in range(128)]

    async def predict(
        self, time_series: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Return dummy predictions."""
        return {
            "next_price": 50100.0,
            "direction_prob": {"up": 0.65, "down": 0.35},
            "volatility_forecast": 0.02,
            "confidence": 0.72
        }

    async def encode_and_predict(
        self, time_series: List[Dict[str, Any]], timestamp: datetime
    ) -> KronosBlock:
        """Convenience method returning complete Kronos block."""
        embedding = await self.encode(time_series)
        prediction = await self.predict(time_series)

        return KronosBlock(
            embedding=embedding,
            prediction=prediction,
            model_version="kronos-stub-v1",
            ts_snapshot=timestamp
        )
