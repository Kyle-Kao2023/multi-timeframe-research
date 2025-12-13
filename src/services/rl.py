"""
RL service: handles episode evaluation and policy hints generation.
"""
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    EvaluateEpisodeRequest, EvaluateEpisodeResponse,
    RewardSignal, PolicyHintsResponse
)
from src.adapters.policy_hints import StubPolicyHintsStore
from src.config.logging import get_logger

logger = get_logger(__name__)


class RLService:
    """Service for RL operations."""

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id
        self.policy_store = StubPolicyHintsStore()

    async def evaluate_episode(
        self, request: EvaluateEpisodeRequest
    ) -> EvaluateEpisodeResponse:
        """Evaluate episode and generate reward signal."""
        # TODO: Fetch episode from DB
        # TODO: Implement reward calculation logic
        # TODO: Generate updated policy hints

        # For now, return mock reward
        reward = RewardSignal(
            episode_id=request.episode_id,
            score=0.75,
            tags=["good_entry", "clean_exit"],
            policy_hints={
                "similar_setups": "continue_taking",
                "confidence_adjustment": 0.05
            },
            policy_hint_version="v1.0.1"
        )

        # TODO: Persist to DB

        logger.info(
            "episode_evaluated",
            extra={
                "trace_id": self.trace_id,
                "episode_id": str(request.episode_id),
                "score": reward.score,
                "tags": reward.tags
            }
        )

        return EvaluateEpisodeResponse(reward_signal=reward)

    async def get_policy_hints(
        self, env_id: str, profile_id: str, symbol: str = None
    ) -> PolicyHintsResponse:
        """Get current policy hints."""
        hints_data = await self.policy_store.get_latest_hints(
            env_id, profile_id, symbol
        )

        return PolicyHintsResponse(
            hints=hints_data["hints"],
            updated_prompt_fragment=hints_data.get("prompt_fragment", ""),
            version=hints_data["version"],
            env_id=env_id,
            profile_id=profile_id
        )
