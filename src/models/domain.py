"""
Pydantic domain models for API requests/responses.
All models include validation and serialization logic.
"""
from datetime import datetime
from typing import Any, Dict, List, Optional, Literal
from uuid import UUID, uuid4
from pydantic import BaseModel, Field, ConfigDict


# ============================================================================
# Perception Models
# ============================================================================

class VisionBlock(BaseModel):
    """Vision parsing output (chart detections, features)."""
    model_config = ConfigDict(from_attributes=True)

    detections: Dict[str, Any] = Field(default_factory=dict, description="YOLO/CV detections")
    features: Dict[str, Any] = Field(default_factory=dict, description="Extracted visual features")
    confidence: float = Field(ge=0.0, le=1.0)
    model_version: str
    ts_snapshot: datetime


class OHLCVBlock(BaseModel):
    """Multi-timeframe OHLCV data."""
    model_config = ConfigDict(from_attributes=True)

    timeframe: str  # e.g., "1m", "5m", "1h"
    data: List[Dict[str, Any]] = Field(description="OHLCV records")
    ts_start: datetime
    ts_end: datetime


class OrderflowBlock(BaseModel):
    """Orderflow analysis (L2, CVD, imbalance, sweeps)."""
    model_config = ConfigDict(from_attributes=True)

    mlofi: Optional[float] = None
    cvd: Optional[float] = None
    walls: List[Dict[str, Any]] = Field(default_factory=list)
    imbalance: Optional[float] = None
    sweeps: List[Dict[str, Any]] = Field(default_factory=list)
    ts_snapshot: datetime


class KronosBlock(BaseModel):
    """Kronos time-series encoder/predictor output."""
    model_config = ConfigDict(from_attributes=True)

    embedding: List[float] = Field(description="Time-series embedding vector")
    prediction: Optional[Dict[str, Any]] = None
    model_version: str
    ts_snapshot: datetime


class MarketStateRequest(BaseModel):
    """Request to build market state."""
    symbol: str
    ts_market_state: datetime
    mode: Literal["observe", "semi", "auto"] = "observe"
    env_id: str
    profile_id: str
    vision_job_id: Optional[str] = None
    include_vision: bool = True
    include_orderflow: bool = True
    include_kronos: bool = True


class MarketState(BaseModel):
    """Complete market state snapshot."""
    model_config = ConfigDict(from_attributes=True)

    market_state_id: UUID = Field(default_factory=uuid4)
    symbol: str
    ts_market_state: datetime
    ts_ohlcv_snapshot: datetime
    ts_orderflow_snapshot: Optional[datetime] = None
    ts_vision_snapshot: Optional[datetime] = None
    mode: Literal["observe", "semi", "auto"]
    env_id: str
    profile_id: str

    # Data blocks (stored as JSONB in DB)
    ohlcv_blocks: List[OHLCVBlock] = Field(default_factory=list)
    orderflow_block: Optional[OrderflowBlock] = None
    vision_block: Optional[VisionBlock] = None
    kronos_block: Optional[KronosBlock] = None

    # Versioning for reproducibility
    feature_schema_version: str = "1.0.0"
    data_version_hash: str
    model_versions: Dict[str, str] = Field(default_factory=dict)


class VisionParseJobRequest(BaseModel):
    """Request to parse chart screenshot."""
    image_url: str
    symbol: str
    ts_snapshot: datetime
    profile_id: str


class VisionParseJobResponse(BaseModel):
    """Response with async job ID."""
    job_id: str
    status: Literal["pending", "running", "completed", "failed"]


class VisionJobStatus(BaseModel):
    """Vision job status response."""
    job_id: str
    status: Literal["pending", "running", "completed", "failed"]
    vision_block: Optional[VisionBlock] = None
    error: Optional[str] = None
    created_at: datetime
    updated_at: datetime


# ============================================================================
# Agent Models
# ============================================================================

class ToolCall(BaseModel):
    """Tool call made by agent."""
    tool_name: str
    arguments: Dict[str, Any]
    result: Optional[Dict[str, Any]] = None


class TradeProposal(BaseModel):
    """Trade proposal from agent."""
    model_config = ConfigDict(from_attributes=True)

    proposal_id: UUID = Field(default_factory=uuid4)
    market_state_id: UUID
    side: Literal["long", "short", "skip"]
    size: Optional[float] = None
    leverage: Optional[float] = None
    entry_logic: Literal["market", "limit", "zone"] = "market"
    entry_price: Optional[float] = None
    entry_zone_low: Optional[float] = None
    entry_zone_high: Optional[float] = None
    sl: Optional[float] = None
    tp: Optional[float] = None
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str
    reasoning_ref: Optional[str] = None  # Blob storage reference
    tool_calls: List[ToolCall] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ProposeTradesRequest(BaseModel):
    """Request to generate trade proposals."""
    market_state_id: UUID
    mode: Literal["observe", "semi", "auto"] = "observe"
    policy_hint_version: Optional[str] = None


class ProposeTradesResponse(BaseModel):
    """Response with trade proposals."""
    proposals: List[TradeProposal]
    agent_log: str
    agent_log_ref: Optional[str] = None  # Blob storage reference
    tools_used: List[str]
    model_version: str
    policy_hint_version: Optional[str] = None


# ============================================================================
# Execution Models
# ============================================================================

class Fill(BaseModel):
    """Individual fill details."""
    price: float
    quantity: float
    slippage: float
    fee: float
    timestamp: datetime


class TradeResult(BaseModel):
    """Dry-run execution result."""
    model_config = ConfigDict(from_attributes=True)

    result_id: UUID = Field(default_factory=uuid4)
    proposal_id: UUID
    fills: List[Fill] = Field(default_factory=list)
    pnl: float
    pnl_pct: float
    mae: float  # Maximum Adverse Excursion
    mfe: float  # Maximum Favorable Excursion
    violations: List[str] = Field(default_factory=list)
    equity_before: float
    equity_after: float
    latency_ms: float
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ExecuteDryRunRequest(BaseModel):
    """Request to execute dry-run."""
    proposal_id: UUID
    equity: float = 10000.0
    slippage_model: str = "default"


# ============================================================================
# Memory Models
# ============================================================================

class Episode(BaseModel):
    """Complete trading episode record."""
    model_config = ConfigDict(from_attributes=True)

    episode_id: UUID = Field(default_factory=uuid4)
    market_state_id: UUID
    proposal_id: UUID
    result_id: Optional[UUID] = None

    # Metadata
    symbol: str
    env_id: str
    profile_id: str
    mode: Literal["observe", "semi", "auto"]

    # Execution details
    agent_log: str
    agent_log_ref: Optional[str] = None
    tools_used: List[str]
    outcome: Literal["win", "loss", "skip"]

    # Human feedback
    human_feedback: Optional[str] = None
    tags: List[str] = Field(default_factory=list)

    # Artifact references
    artifact_refs: Dict[str, str] = Field(default_factory=dict)

    # Versioning
    config_snapshot: Dict[str, Any] = Field(default_factory=dict)
    config_version_ref: Optional[str] = None
    model_versions: Dict[str, str] = Field(default_factory=dict)
    policy_hint_version: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)


class StoreEpisodeRequest(BaseModel):
    """Request to store episode."""
    episode: Episode


class StoreEpisodeResponse(BaseModel):
    """Response with stored episode ID."""
    episode_id: UUID


class QuerySimilarRequest(BaseModel):
    """Request to query similar episodes."""
    market_state_id: Optional[UUID] = None
    embedding: Optional[List[float]] = None
    graph_query: Optional[Dict[str, Any]] = None
    limit: int = 10


class SimilarEpisode(BaseModel):
    """Similar episode with similarity score."""
    episode_id: UUID
    similarity: float
    episode: Episode


class QuerySimilarResponse(BaseModel):
    """Response with similar episodes."""
    episodes: List[SimilarEpisode]


# ============================================================================
# RL Models
# ============================================================================

class RewardSignal(BaseModel):
    """Reinforcement learning reward signal."""
    model_config = ConfigDict(from_attributes=True)

    episode_id: UUID
    score: float
    tags: List[str] = Field(default_factory=list)  # good_entry, bad_entry, etc.
    policy_hints: Dict[str, Any] = Field(default_factory=dict)
    policy_hint_version: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class EvaluateEpisodeRequest(BaseModel):
    """Request to evaluate episode."""
    episode_id: UUID


class EvaluateEpisodeResponse(BaseModel):
    """Response with reward signal."""
    reward_signal: RewardSignal


class PolicyHintsResponse(BaseModel):
    """Response with current policy hints."""
    hints: Dict[str, Any]
    updated_prompt_fragment: str
    version: str
    env_id: str
    profile_id: str


# ============================================================================
# Config Models
# ============================================================================

class RiskConfig(BaseModel):
    """Risk management configuration."""
    model_config = ConfigDict(from_attributes=True)

    max_daily_loss: float
    max_leverage: float
    max_concurrent_trades: int
    cooldown_seconds: int
    env_id: str
    profile_id: str


class AgentModesConfig(BaseModel):
    """Agent mode configuration."""
    model_config = ConfigDict(from_attributes=True)

    current_mode: Literal["observe", "semi", "auto"]
    allowed_modes: List[str]
    env_id: str
    profile_id: str


class ToolsConfig(BaseModel):
    """Tool enable/disable flags."""
    model_config = ConfigDict(from_attributes=True)

    get_htf_structure: bool = True
    get_ltf_microstructure: bool = True
    kronos_predict: bool = True
    analyze_orderflow: bool = True
    query_memory: bool = True
    env_id: str
    profile_id: str


# ============================================================================
# Replay Models
# ============================================================================

class ReplayEpisodeRequest(BaseModel):
    """Request to replay episode."""
    episode_id: UUID
    new_policy_hint_version: Optional[str] = None
    override_config: Optional[Dict[str, Any]] = None


class ReplayEpisodeResponse(BaseModel):
    """Response with replay results."""
    original_episode_id: UUID
    reconstructed_market_state: MarketState
    new_proposal: TradeProposal
    new_result: TradeResult
    comparison: Dict[str, Any]


# ============================================================================
# Job Models
# ============================================================================

class Job(BaseModel):
    """Async job record."""
    model_config = ConfigDict(from_attributes=True)

    job_id: str
    job_type: str
    status: Literal["pending", "running", "completed", "failed"]
    input_data: Dict[str, Any]
    output_data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    trace_id: Optional[str] = None
