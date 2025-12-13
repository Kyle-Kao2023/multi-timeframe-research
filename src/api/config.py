"""
Config API endpoints: risk, agent modes, and tool toggles.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import RiskConfig, AgentModesConfig, ToolsConfig
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.config.logging import get_logger

router = APIRouter(prefix="/config", tags=["config"])
logger = get_logger(__name__)


@router.get("/risk", response_model=RiskConfig)
async def get_risk_config(
    env_id: str = Query(...),
    profile_id: str = Query(...),
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> RiskConfig:
    """Get risk configuration."""
    log_request(trace_id, "/config/risk", env_id=env_id, profile_id=profile_id)

    # TODO: Fetch from DB
    config = RiskConfig(
        max_daily_loss=1000.0,
        max_leverage=5.0,
        max_concurrent_trades=3,
        cooldown_seconds=300,
        env_id=env_id,
        profile_id=profile_id
    )

    log_response(trace_id, "/config/risk", "success")
    return config


@router.put("/risk", response_model=RiskConfig)
async def update_risk_config(
    config: RiskConfig,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> RiskConfig:
    """Update risk configuration."""
    log_request(
        trace_id, "/config/risk",
        env_id=config.env_id,
        profile_id=config.profile_id,
        method="PUT"
    )

    # TODO: Save to DB
    log_response(trace_id, "/config/risk", "success", method="PUT")
    return config


@router.get("/agent_modes", response_model=AgentModesConfig)
async def get_agent_modes(
    env_id: str = Query(...),
    profile_id: str = Query(...),
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> AgentModesConfig:
    """Get agent modes configuration."""
    log_request(trace_id, "/config/agent_modes", env_id=env_id, profile_id=profile_id)

    # TODO: Fetch from DB
    config = AgentModesConfig(
        current_mode="observe",
        allowed_modes=["observe", "semi", "auto"],
        env_id=env_id,
        profile_id=profile_id
    )

    log_response(trace_id, "/config/agent_modes", "success")
    return config


@router.put("/agent_modes", response_model=AgentModesConfig)
async def update_agent_modes(
    config: AgentModesConfig,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> AgentModesConfig:
    """Update agent modes configuration."""
    log_request(
        trace_id, "/config/agent_modes",
        env_id=config.env_id,
        profile_id=config.profile_id,
        method="PUT"
    )

    # TODO: Save to DB
    log_response(trace_id, "/config/agent_modes", "success", method="PUT")
    return config


@router.get("/tools", response_model=ToolsConfig)
async def get_tools_config(
    env_id: str = Query(...),
    profile_id: str = Query(...),
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> ToolsConfig:
    """Get tools configuration."""
    log_request(trace_id, "/config/tools", env_id=env_id, profile_id=profile_id)

    # TODO: Fetch from DB
    config = ToolsConfig(
        get_htf_structure=True,
        get_ltf_microstructure=True,
        kronos_predict=True,
        analyze_orderflow=True,
        query_memory=True,
        env_id=env_id,
        profile_id=profile_id
    )

    log_response(trace_id, "/config/tools", "success")
    return config


@router.put("/tools", response_model=ToolsConfig)
async def update_tools_config(
    config: ToolsConfig,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> ToolsConfig:
    """Update tools configuration."""
    log_request(
        trace_id, "/config/tools",
        env_id=config.env_id,
        profile_id=config.profile_id,
        method="PUT"
    )

    # TODO: Save to DB
    log_response(trace_id, "/config/tools", "success", method="PUT")
    return config
