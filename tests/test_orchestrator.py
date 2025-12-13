"""
Test episode orchestrator.
"""
import pytest
from datetime import datetime, timedelta
from uuid import uuid4

from src.orchestrator.episode import EpisodeOrchestrator
from src.db.session import get_session


@pytest.mark.asyncio
async def test_orchestrator_stub_flow(test_session):
    """Test orchestrator with stub implementations."""
    orchestrator = EpisodeOrchestrator(test_session, trace_id="test-trace")

    # Run episode
    ts_now = datetime.utcnow()
    ts_range = (ts_now - timedelta(hours=1), ts_now)

    episode_id = await orchestrator.run_episode(
        symbol="BTCUSDT",
        ts_range=ts_range,
        mode="observe",
        env_id="test",
        profile_id="test",
        dry_run=True
    )

    assert episode_id is not None
    assert isinstance(episode_id, type(uuid4()))


@pytest.mark.asyncio
async def test_orchestrator_call_sequence(test_session, mocker):
    """Test that orchestrator calls services in correct order."""
    orchestrator = EpisodeOrchestrator(test_session, trace_id="test-trace")

    # Mock service methods to track call order
    calls = []

    async def mock_build_market_state(*args, **kwargs):
        calls.append("build_market_state")
        from src.models.domain import MarketState
        return MarketState(
            market_state_id=uuid4(),
            symbol="BTCUSDT",
            ts_market_state=datetime.utcnow(),
            ts_ohlcv_snapshot=datetime.utcnow(),
            mode="observe",
            env_id="test",
            profile_id="test",
            data_version_hash="test"
        )

    async def mock_propose_trades(*args, **kwargs):
        calls.append("propose_trades")
        from src.models.domain import ProposeTradesResponse, TradeProposal
        return ProposeTradesResponse(
            proposals=[TradeProposal(
                market_state_id=uuid4(),
                side="long",
                confidence=0.75,
                reasoning="Test"
            )],
            agent_log="Test log",
            tools_used=["test_tool"],
            model_version="test-v1"
        )

    async def mock_execute_dryrun(*args, **kwargs):
        calls.append("execute_dryrun")
        from src.models.domain import TradeResult
        return TradeResult(
            proposal_id=uuid4(),
            pnl=100.0,
            pnl_pct=1.0,
            mae=-50.0,
            mfe=150.0,
            equity_before=10000.0,
            equity_after=10100.0,
            latency_ms=100.0
        )

    async def mock_store_episode(*args, **kwargs):
        calls.append("store_episode")

    async def mock_evaluate_episode(*args, **kwargs):
        calls.append("evaluate_episode")
        from src.models.domain import RewardSignal
        return RewardSignal(
            episode_id=uuid4(),
            score=0.8,
            tags=["test"],
            policy_hints={},
            policy_hint_version="v1"
        )

    # Apply mocks
    mocker.patch.object(orchestrator.perception, "build_market_state", mock_build_market_state)
    mocker.patch.object(orchestrator.agent, "propose_trades", mock_propose_trades)
    mocker.patch.object(orchestrator.execution, "execute_dryrun", mock_execute_dryrun)
    mocker.patch.object(orchestrator.memory, "store_episode", mock_store_episode)
    mocker.patch.object(orchestrator.rl, "evaluate_episode", mock_evaluate_episode)

    # Run episode
    ts_now = datetime.utcnow()
    ts_range = (ts_now - timedelta(hours=1), ts_now)

    await orchestrator.run_episode(
        symbol="BTCUSDT",
        ts_range=ts_range,
        mode="observe",
        env_id="test",
        profile_id="test"
    )

    # Verify call order
    assert calls == [
        "build_market_state",
        "propose_trades",
        "execute_dryrun",
        "store_episode",
        "evaluate_episode"
    ]
