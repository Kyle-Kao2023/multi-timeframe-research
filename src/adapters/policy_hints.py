"""
Policy hints store interface and stub implementation.
Manages RL-generated policy hints for agent behavior.
"""
from typing import Dict, Any, Optional, Protocol


class PolicyHintsStore(Protocol):
    """Interface for policy hints storage."""

    async def get_latest_hints(
        self, env_id: str, profile_id: str, symbol: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get latest policy hints for env/profile/symbol."""
        ...

    async def save_hints(
        self,
        env_id: str,
        profile_id: str,
        hints: Dict[str, Any],
        version: str,
        symbol: Optional[str] = None
    ):
        """Save new policy hints."""
        ...


class StubPolicyHintsStore:
    """Stub implementation with in-memory storage."""

    def __init__(self):
        self._hints: Dict[str, Dict[str, Any]] = {}

    def _make_key(self, env_id: str, profile_id: str, symbol: Optional[str] = None) -> str:
        """Create storage key."""
        if symbol:
            return f"{env_id}:{profile_id}:{symbol}"
        return f"{env_id}:{profile_id}"

    async def get_latest_hints(
        self, env_id: str, profile_id: str, symbol: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get latest hints (or defaults)."""
        key = self._make_key(env_id, profile_id, symbol)
        return self._hints.get(key, self._get_default_hints())

    async def save_hints(
        self,
        env_id: str,
        profile_id: str,
        hints: Dict[str, Any],
        version: str,
        symbol: Optional[str] = None
    ):
        """Save hints to memory."""
        key = self._make_key(env_id, profile_id, symbol)
        self._hints[key] = {
            "hints": hints,
            "version": version
        }

    def _get_default_hints(self) -> Dict[str, Any]:
        """Return default policy hints."""
        return {
            "hints": {
                "risk_appetite": 0.5,
                "prefer_htf_confirmation": True,
                "avoid_low_volume": True,
                "min_confidence_threshold": 0.6
            },
            "version": "default-v1",
            "prompt_fragment": (
                "Apply these policy guidelines:\n"
                "- Moderate risk appetite (0.5)\n"
                "- Prefer higher timeframe trend confirmation\n"
                "- Avoid trades during low volume periods\n"
                "- Minimum confidence threshold: 0.6"
            )
        }
