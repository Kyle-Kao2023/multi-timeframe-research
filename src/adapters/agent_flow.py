"""
AgentFlow LLM client interface and stub implementation.
"""
from typing import Dict, Any, List, Protocol
from src.models.domain import TradeProposal, ToolCall, MarketState


class AgentFlowClient(Protocol):
    """Interface for LLM agent with tool calling."""

    async def propose_trades(
        self,
        market_state: MarketState,
        tools: List[Dict[str, Any]],
        policy_hints: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Call LLM agent to propose trades.
        Returns proposals, reasoning, and tool calls.
        """
        ...


class StubAgentFlowClient:
    """Stub implementation returning deterministic proposals."""

    async def propose_trades(
        self,
        market_state: MarketState,
        tools: List[Dict[str, Any]],
        policy_hints: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Return dummy trade proposal."""
        # Simulate tool calls
        tool_calls = [
            ToolCall(
                tool_name="get_htf_structure",
                arguments={"timeframe": "1h"},
                result={"trend": "bullish", "strength": 0.7}
            ),
            ToolCall(
                tool_name="analyze_orderflow",
                arguments={},
                result={"imbalance": "buy_side", "strength": 0.6}
            )
        ]

        # Simulate agent reasoning
        reasoning = (
            f"Market Analysis for {market_state.symbol}:\n"
            "1. HTF trend is bullish with strength 0.7\n"
            "2. Orderflow shows buy-side imbalance\n"
            "3. Support visible at 49800, resistance at 50200\n"
            "Decision: LONG entry with tight stop below support"
        )

        # Create proposal
        proposal = {
            "side": "long",
            "size": 0.1,
            "leverage": 3.0,
            "entry_logic": "limit",
            "entry_price": 49950.0,
            "sl": 49700.0,
            "tp": 50500.0,
            "confidence": 0.75,
            "reasoning": reasoning,
            "tool_calls": [tc.model_dump() for tc in tool_calls]
        }

        return {
            "proposals": [proposal],
            "agent_log": f"Full reasoning trace:\n{reasoning}\n\nTool calls: {len(tool_calls)}",
            "tools_used": ["get_htf_structure", "analyze_orderflow"],
            "model_version": "gpt-4-stub"
        }
