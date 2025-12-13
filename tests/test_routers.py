"""
Test API routers.
"""
import pytest
from datetime import datetime
from uuid import uuid4


@pytest.mark.asyncio
async def test_root_endpoint(client):
    """Test root endpoint."""
    response = await client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data


@pytest.mark.asyncio
async def test_health_endpoint(client):
    """Test health check endpoint."""
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


@pytest.mark.asyncio
async def test_build_market_state(client):
    """Test market state building endpoint."""
    request_data = {
        "symbol": "BTCUSDT",
        "ts_market_state": datetime.utcnow().isoformat(),
        "mode": "observe",
        "env_id": "test",
        "profile_id": "test"
    }

    response = await client.post("/perception/market_state/build", json=request_data)
    assert response.status_code == 200

    data = response.json()
    assert data["symbol"] == "BTCUSDT"
    assert data["mode"] == "observe"
    assert "market_state_id" in data


@pytest.mark.asyncio
async def test_parse_chart_async(client):
    """Test async chart parsing endpoint."""
    request_data = {
        "image_url": "http://example.com/chart.png",
        "symbol": "BTCUSDT",
        "ts_snapshot": datetime.utcnow().isoformat(),
        "profile_id": "test"
    }

    response = await client.post("/perception/vision/parse_chart", json=request_data)
    assert response.status_code == 200

    data = response.json()
    assert "job_id" in data
    assert data["status"] in ["pending", "running", "completed", "failed"]


@pytest.mark.asyncio
async def test_propose_trades(client):
    """Test trade proposal endpoint."""
    request_data = {
        "market_state_id": str(uuid4()),
        "mode": "observe"
    }

    response = await client.post("/agent/propose_trades", json=request_data)
    assert response.status_code == 200

    data = response.json()
    assert "proposals" in data
    assert "agent_log" in data
    assert "tools_used" in data
    assert isinstance(data["proposals"], list)


@pytest.mark.asyncio
async def test_execute_dryrun(client):
    """Test dry-run execution endpoint."""
    request_data = {
        "proposal_id": str(uuid4()),
        "equity": 10000.0
    }

    response = await client.post("/execution/dryrun/execute", json=request_data)
    assert response.status_code == 200

    data = response.json()
    assert "result_id" in data
    assert "pnl" in data
    assert "mae" in data
    assert "mfe" in data


@pytest.mark.asyncio
async def test_get_risk_config(client):
    """Test get risk config endpoint."""
    response = await client.get(
        "/config/risk",
        params={"env_id": "test", "profile_id": "test"}
    )
    assert response.status_code == 200

    data = response.json()
    assert "max_daily_loss" in data
    assert "max_leverage" in data
    assert "max_concurrent_trades" in data


@pytest.mark.asyncio
async def test_get_policy_hints(client):
    """Test get policy hints endpoint."""
    response = await client.get(
        "/rl/policy_hints",
        params={"env_id": "test", "profile_id": "test"}
    )
    assert response.status_code == 200

    data = response.json()
    assert "hints" in data
    assert "version" in data
    assert "updated_prompt_fragment" in data
