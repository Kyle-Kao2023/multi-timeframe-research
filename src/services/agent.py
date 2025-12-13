"""
Agent service: handles trade proposal generation.
"""
from uuid import uuid4
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    ProposeTradesRequest, ProposeTradesResponse, TradeProposal, ToolCall
)
from src.adapters.agent_flow import StubAgentFlowClient
from src.adapters.policy_hints import StubPolicyHintsStore
from src.config.logging import get_logger

logger = get_logger(__name__)


class AgentService:
    """Service for agent operations."""

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id
        self.agent_client = StubAgentFlowClient()
        self.policy_store = StubPolicyHintsStore()

    async def propose_trades(
        self, request: ProposeTradesRequest
    ) -> ProposeTradesResponse:
        """Generate trade proposals from agent."""
        # TODO: Fetch market_state from DB
        # For now, create a mock market state
        from src.models.domain import MarketState
        from datetime import datetime

        market_state = MarketState(
            market_state_id=request.market_state_id,
            symbol="BTCUSDT",
            ts_market_state=datetime.utcnow(),
            ts_ohlcv_snapshot=datetime.utcnow(),
            mode=request.mode,
            env_id="default",
            profile_id="default",
            data_version_hash="mock_hash"
        )

        # Fetch policy hints BEFORE calling LLM (as per spec requirement)
        # This ensures the agent uses the latest RL-generated hints/constraints
        # Note: In production, this fetches live hints; stub returns defaults
        policy_data = await self.policy_store.get_latest_hints(
            market_state.env_id,
            market_state.profile_id,
            market_state.symbol
        )

        # Define available tools
        tools = [
            {"name": "get_htf_structure", "enabled": True},
            {"name": "get_ltf_microstructure", "enabled": True},
            {"name": "kronos_predict", "enabled": True},
            {"name": "analyze_orderflow", "enabled": True},
            {"name": "query_memory", "enabled": True}
        ]

        # Call agent
        result = await self.agent_client.propose_trades(
            market_state,
            tools,
            policy_data.get("hints", {})
        )

        # Convert to Pydantic models
        proposals = []
        for p_data in result["proposals"]:
            proposal = TradeProposal(
                proposal_id=uuid4(),
                market_state_id=request.market_state_id,
                **p_data
            )
            proposals.append(proposal)

        # TODO: Persist proposals to DB

        return ProposeTradesResponse(
            proposals=proposals,
            agent_log=result["agent_log"],
            tools_used=result["tools_used"],
            model_version=result["model_version"],
            policy_hint_version=policy_data.get("version")
        )
