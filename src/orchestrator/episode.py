"""
Episode orchestrator: coordinates full trading episode flow.
Handles: build_state -> propose -> execute -> store -> evaluate.
"""
from datetime import datetime
from typing import Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    MarketStateRequest, MarketState,
    ProposeTradesRequest, ProposeTradesResponse,
    ExecuteDryRunRequest, TradeResult,
    StoreEpisodeRequest, Episode,
    EvaluateEpisodeRequest, RewardSignal
)
from src.services.perception import PerceptionService
from src.services.agent import AgentService
from src.services.execution import ExecutionService
from src.services.memory import MemoryService
from src.services.rl import RLService
from src.config.logging import get_logger
from src.utils.errors import OrchestrationError

logger = get_logger(__name__)


class EpisodeOrchestrator:
    """
    Orchestrates complete trading episode with error handling and compensation.
    """

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id
        self.perception = PerceptionService(db, trace_id)
        self.agent = AgentService(db, trace_id)
        self.execution = ExecutionService(db, trace_id)
        self.memory = MemoryService(db, trace_id)
        self.rl = RLService(db, trace_id)

    async def run_episode(
        self,
        symbol: str,
        ts_range: Tuple[datetime, datetime],
        mode: str = "observe",
        env_id: str = "default",
        profile_id: str = "default",
        dry_run: bool = True,
        vision_job_id: Optional[str] = None,
        equity: float = 10000.0,
        max_retries: int = 3
    ) -> UUID:
        """
        Execute complete trading episode.

        Args:
            symbol: Trading pair symbol
            ts_range: (start_time, end_time) for market data
            mode: observe/semi/auto
            env_id: Environment identifier
            profile_id: User/profile identifier
            dry_run: Execute in dry-run mode (always True for MVP)
            vision_job_id: Optional vision job ID if chart already parsed
            equity: Starting equity for dry-run
            max_retries: Max retries for transient failures

        Returns:
            episode_id: UUID of created episode

        Raises:
            OrchestrationError: If episode fails unrecoverably
        """
        episode_id = uuid4()
        ts_start, ts_end = ts_range

        logger.info(
            "episode_start",
            extra={
                "trace_id": self.trace_id,
                "episode_id": str(episode_id),
                "symbol": symbol,
                "mode": mode,
                "env_id": env_id,
                "profile_id": profile_id
            }
        )

        market_state: Optional[MarketState] = None
        proposals: Optional[ProposeTradesResponse] = None
        result: Optional[TradeResult] = None
        reward: Optional[RewardSignal] = None

        try:
            # Step 1: Build market state
            market_state = await self._build_market_state_with_retry(
                symbol, ts_end, mode, env_id, profile_id, vision_job_id, max_retries
            )

            # Step 2: Propose trades
            proposals = await self._propose_trades_with_retry(
                market_state.market_state_id, mode, max_retries
            )

            # Step 3: Execute dry-run (only if not skip)
            if proposals.proposals and proposals.proposals[0].side != "skip":
                result = await self._execute_dryrun_with_retry(
                    proposals.proposals[0].proposal_id, equity, max_retries
                )

            # Step 4: Store episode
            episode = await self._build_episode(
                episode_id, market_state, proposals, result,
                symbol, env_id, profile_id, mode
            )
            await self._store_episode_with_retry(episode, max_retries)

            # Step 5: Evaluate episode
            reward = await self._evaluate_episode_with_retry(episode_id, max_retries)

            logger.info(
                "episode_complete",
                extra={
                    "trace_id": self.trace_id,
                    "episode_id": str(episode_id),
                    "outcome": episode.outcome,
                    "reward_score": reward.score if reward else None
                }
            )

            return episode_id

        except Exception as e:
            logger.error(
                "episode_failed",
                extra={
                    "trace_id": self.trace_id,
                    "episode_id": str(episode_id),
                    "error": str(e)
                },
                exc_info=True
            )

            # Compensation: store failed episode for debugging
            await self._store_failed_episode(
                episode_id, market_state, proposals, result, symbol, env_id, profile_id, mode, str(e)
            )

            raise OrchestrationError(f"Episode {episode_id} failed: {e}") from e

    async def _build_market_state_with_retry(
        self, symbol: str, ts: datetime, mode: str, env_id: str, profile_id: str,
        vision_job_id: Optional[str], max_retries: int
    ) -> MarketState:
        """Build market state with retry logic."""
        request = MarketStateRequest(
            symbol=symbol,
            ts_market_state=ts,
            mode=mode,
            env_id=env_id,
            profile_id=profile_id,
            vision_job_id=vision_job_id
        )

        for attempt in range(max_retries):
            try:
                return await self.perception.build_market_state(request)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                logger.warning(
                    f"Market state build failed (attempt {attempt + 1}/{max_retries}): {e}"
                )
                # TODO: Add exponential backoff

    async def _propose_trades_with_retry(
        self, market_state_id: UUID, mode: str, max_retries: int
    ) -> ProposeTradesResponse:
        """Propose trades with retry logic."""
        request = ProposeTradesRequest(
            market_state_id=market_state_id,
            mode=mode
        )

        for attempt in range(max_retries):
            try:
                return await self.agent.propose_trades(request)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                logger.warning(
                    f"Trade proposal failed (attempt {attempt + 1}/{max_retries}): {e}"
                )
                # TODO: Add exponential backoff

    async def _execute_dryrun_with_retry(
        self, proposal_id: UUID, equity: float, max_retries: int
    ) -> TradeResult:
        """Execute dry-run with retry logic."""
        request = ExecuteDryRunRequest(
            proposal_id=proposal_id,
            equity=equity
        )

        for attempt in range(max_retries):
            try:
                return await self.execution.execute_dryrun(request)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                logger.warning(
                    f"Dry-run execution failed (attempt {attempt + 1}/{max_retries}): {e}"
                )
                # TODO: Add exponential backoff

    async def _store_episode_with_retry(
        self, episode: Episode, max_retries: int
    ):
        """Store episode with retry logic."""
        request = StoreEpisodeRequest(episode=episode)

        for attempt in range(max_retries):
            try:
                await self.memory.store_episode(request)
                return
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                logger.warning(
                    f"Episode storage failed (attempt {attempt + 1}/{max_retries}): {e}"
                )
                # TODO: Add exponential backoff

    async def _evaluate_episode_with_retry(
        self, episode_id: UUID, max_retries: int
    ) -> RewardSignal:
        """Evaluate episode with retry logic."""
        request = EvaluateEpisodeRequest(episode_id=episode_id)

        for attempt in range(max_retries):
            try:
                response = await self.rl.evaluate_episode(request)
                return response.reward_signal
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                logger.warning(
                    f"Episode evaluation failed (attempt {attempt + 1}/{max_retries}): {e}"
                )
                # TODO: Add exponential backoff

    async def _build_episode(
        self,
        episode_id: UUID,
        market_state: MarketState,
        proposals: ProposeTradesResponse,
        result: Optional[TradeResult],
        symbol: str,
        env_id: str,
        profile_id: str,
        mode: str
    ) -> Episode:
        """Build episode object from components."""
        proposal = proposals.proposals[0]  # Take first proposal
        outcome = self._determine_outcome(proposal, result)

        return Episode(
            episode_id=episode_id,
            market_state_id=market_state.market_state_id,
            proposal_id=proposal.proposal_id,
            result_id=result.result_id if result else None,
            symbol=symbol,
            env_id=env_id,
            profile_id=profile_id,
            mode=mode,
            agent_log=proposals.agent_log,
            tools_used=proposals.tools_used,
            outcome=outcome,
            model_versions={
                "agent": proposals.model_version,
                **market_state.model_versions
            },
            policy_hint_version=proposals.policy_hint_version,
            config_snapshot={}  # TODO: Fetch current config
        )

    def _determine_outcome(
        self, proposal, result: Optional[TradeResult]
    ) -> str:
        """Determine episode outcome."""
        if proposal.side == "skip":
            return "skip"
        if not result:
            return "skip"
        return "win" if result.pnl > 0 else "loss"

    async def _store_failed_episode(
        self,
        episode_id: UUID,
        market_state: Optional[MarketState],
        proposals: Optional[ProposeTradesResponse],
        result: Optional[TradeResult],
        symbol: str,
        env_id: str,
        profile_id: str,
        mode: str,
        error: str
    ):
        """Store failed episode for debugging."""
        try:
            # Create minimal episode record
            episode = Episode(
                episode_id=episode_id,
                market_state_id=market_state.market_state_id if market_state else uuid4(),
                proposal_id=proposals.proposals[0].proposal_id if proposals else uuid4(),
                result_id=result.result_id if result else None,
                symbol=symbol,
                env_id=env_id,
                profile_id=profile_id,
                mode=mode,
                agent_log=f"FAILED: {error}",
                tools_used=[],
                outcome="loss",
                tags=["failed"],
                human_feedback=error
            )
            await self.memory.store_episode(StoreEpisodeRequest(episode=episode))
        except Exception as e:
            logger.error(f"Failed to store failed episode: {e}")
