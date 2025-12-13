"""
Vision parser interface and stub implementation.
"""
from datetime import datetime
from typing import Dict, Any, Protocol
from src.models.domain import VisionBlock


class VisionParser(Protocol):
    """Interface for chart vision parsing."""

    async def parse_chart(
        self, image_url: str, symbol: str, timestamp: datetime
    ) -> VisionBlock:
        """Parse chart screenshot and extract visual features."""
        ...


class StubVisionParser:
    """Stub implementation returning dummy vision features."""

    async def parse_chart(
        self, image_url: str, symbol: str, timestamp: datetime
    ) -> VisionBlock:
        """Return dummy vision features."""
        return VisionBlock(
            detections={
                "support_levels": [49800.0, 49500.0],
                "resistance_levels": [50200.0, 50500.0],
                "trend_lines": [
                    {"type": "ascending", "points": [[1, 49500], [2, 49800]]}
                ],
                "patterns": ["bull_flag"]
            },
            features={
                "candle_colors": {"green": 6, "red": 4},
                "volume_profile": "increasing",
                "wick_analysis": {"upper_wick_ratio": 0.3, "lower_wick_ratio": 0.2}
            },
            confidence=0.85,
            model_version="yolo-v8-stub",
            ts_snapshot=timestamp
        )
