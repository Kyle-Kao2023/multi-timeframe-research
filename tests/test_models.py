"""
Test Pydantic models validation.
"""
import pytest
from datetime import datetime
from uuid import uuid4

from src.models.domain import (
    MarketState, TradeProposal, TradeResult,
    Episode, RewardSignal, VisionBlock, OHLCVBlock
)


def test_market_state_validation():
    """Test MarketState model validation."""
    state = MarketState(
        symbol="BTCUSDT",
        ts_market_state=datetime.utcnow(),
        ts_ohlcv_snapshot=datetime.utcnow(),
        mode="observe",
        env_id="test",
        profile_id="test",
        data_version_hash="test_hash"
    )

    assert state.symbol == "BTCUSDT"
    assert state.mode == "observe"
    assert state.ohlcv_blocks == []


def test_trade_proposal_validation():
    """Test TradeProposal model validation."""
    proposal = TradeProposal(
        market_state_id=uuid4(),
        side="long",
        confidence=0.75,
        reasoning="Test reasoning"
    )

    assert proposal.side == "long"
    assert 0 <= proposal.confidence <= 1
    assert proposal.tool_calls == []


def test_trade_proposal_confidence_validation():
    """Test confidence must be between 0 and 1."""
    with pytest.raises(ValueError):
        TradeProposal(
            market_state_id=uuid4(),
            side="long",
            confidence=1.5,  # Invalid
            reasoning="Test"
        )


def test_trade_result_validation():
    """Test TradeResult model validation."""
    result = TradeResult(
        proposal_id=uuid4(),
        pnl=100.0,
        pnl_pct=2.0,
        mae=-50.0,
        mfe=150.0,
        equity_before=10000.0,
        equity_after=10100.0,
        latency_ms=100.0
    )

    assert result.pnl == 100.0
    assert result.equity_after > result.equity_before


def test_episode_validation():
    """Test Episode model validation."""
    episode = Episode(
        market_state_id=uuid4(),
        proposal_id=uuid4(),
        symbol="BTCUSDT",
        env_id="test",
        profile_id="test",
        mode="observe",
        agent_log="Test log",
        tools_used=["tool1", "tool2"],
        outcome="win"
    )

    assert episode.outcome == "win"
    assert len(episode.tools_used) == 2
    assert episode.tags == []


def test_reward_signal_validation():
    """Test RewardSignal model validation."""
    reward = RewardSignal(
        episode_id=uuid4(),
        score=0.8,
        tags=["good_entry"],
        policy_hints={"test": "hint"},
        policy_hint_version="v1"
    )

    assert reward.score == 0.8
    assert "good_entry" in reward.tags


def test_vision_block_validation():
    """Test VisionBlock model validation."""
    vision = VisionBlock(
        detections={"support": [50000.0]},
        features={"trend": "bullish"},
        confidence=0.85,
        model_version="test-v1",
        ts_snapshot=datetime.utcnow()
    )

    assert vision.confidence == 0.85
    assert vision.model_version == "test-v1"


def test_ohlcv_block_validation():
    """Test OHLCVBlock model validation."""
    block = OHLCVBlock(
        timeframe="1h",
        data=[{"open": 50000, "high": 50100, "low": 49900, "close": 50050}],
        ts_start=datetime.utcnow(),
        ts_end=datetime.utcnow()
    )

    assert block.timeframe == "1h"
    assert len(block.data) == 1
