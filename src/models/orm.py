"""
SQLAlchemy ORM models for database persistence.
Uses async SQLAlchemy 2.0 with Postgres + JSONB columns.
"""
from datetime import datetime
from uuid import UUID, uuid4
from sqlalchemy import (
    Column, String, Float, Integer, DateTime, JSON, Text,
    ForeignKey, Index, CheckConstraint, UniqueConstraint, Enum
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    """Base class for all ORM models."""
    pass


# ============================================================================
# Market State Tables
# ============================================================================

class MarketStateORM(Base):
    """Market state snapshots."""
    __tablename__ = "market_states"

    market_state_id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    ts_market_state = Column(DateTime(timezone=True), nullable=False, index=True)
    ts_ohlcv_snapshot = Column(DateTime(timezone=True), nullable=False)
    ts_orderflow_snapshot = Column(DateTime(timezone=True))
    ts_vision_snapshot = Column(DateTime(timezone=True))

    mode = Column(String(10), nullable=False)
    env_id = Column(String(50), nullable=False, index=True)
    profile_id = Column(String(50), nullable=False, index=True)

    # JSONB data blocks for flexible schema
    ohlcv_blocks = Column(JSONB, nullable=False, default=list)
    orderflow_block = Column(JSONB)
    vision_block = Column(JSONB)
    kronos_block = Column(JSONB)

    # Versioning
    feature_schema_version = Column(String(20), nullable=False, default="1.0.0")
    data_version_hash = Column(String(64), nullable=False)
    model_versions = Column(JSONB, nullable=False, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Indexes for common queries
    __table_args__ = (
        Index("ix_market_state_symbol_ts", "symbol", "ts_market_state"),
        Index("ix_market_state_env_profile", "env_id", "profile_id"),
    )

    # Relationships
    proposals = relationship("TradeProposalORM", back_populates="market_state")
    episodes = relationship("EpisodeORM", back_populates="market_state")


# ============================================================================
# Agent Tables
# ============================================================================

class TradeProposalORM(Base):
    """Trade proposals from agent."""
    __tablename__ = "trade_proposals"

    proposal_id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    market_state_id = Column(PG_UUID(as_uuid=True), ForeignKey("market_states.market_state_id"), nullable=False, index=True)

    side = Column(String(10), nullable=False)
    size = Column(Float)
    leverage = Column(Float)
    entry_logic = Column(String(10), nullable=False, default="market")
    entry_price = Column(Float)
    entry_zone_low = Column(Float)
    entry_zone_high = Column(Float)
    sl = Column(Float)
    tp = Column(Float)
    confidence = Column(Float, nullable=False)

    reasoning = Column(Text, nullable=False)
    reasoning_ref = Column(String(500))  # Blob storage reference
    tool_calls = Column(JSONB, nullable=False, default=list)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        CheckConstraint("confidence >= 0 AND confidence <= 1", name="check_confidence_range"),
    )

    # Relationships
    market_state = relationship("MarketStateORM", back_populates="proposals")
    results = relationship("TradeResultORM", back_populates="proposal")
    episodes = relationship("EpisodeORM", back_populates="proposal")


# ============================================================================
# Execution Tables
# ============================================================================

class TradeResultORM(Base):
    """Dry-run execution results."""
    __tablename__ = "trade_results"

    result_id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    proposal_id = Column(PG_UUID(as_uuid=True), ForeignKey("trade_proposals.proposal_id"), nullable=False, index=True)

    fills = Column(JSONB, nullable=False, default=list)
    pnl = Column(Float, nullable=False)
    pnl_pct = Column(Float, nullable=False)
    mae = Column(Float, nullable=False)
    mfe = Column(Float, nullable=False)
    violations = Column(JSONB, nullable=False, default=list)

    equity_before = Column(Float, nullable=False)
    equity_after = Column(Float, nullable=False)
    latency_ms = Column(Float, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    proposal = relationship("TradeProposalORM", back_populates="results")
    episodes = relationship("EpisodeORM", back_populates="result")


# ============================================================================
# Episode Tables
# ============================================================================

class EpisodeORM(Base):
    """Complete trading episodes."""
    __tablename__ = "episodes"

    episode_id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    market_state_id = Column(PG_UUID(as_uuid=True), ForeignKey("market_states.market_state_id"), nullable=False, index=True)
    proposal_id = Column(PG_UUID(as_uuid=True), ForeignKey("trade_proposals.proposal_id"), nullable=False, index=True)
    result_id = Column(PG_UUID(as_uuid=True), ForeignKey("trade_results.result_id"), index=True)

    # Metadata
    symbol = Column(String(20), nullable=False, index=True)
    env_id = Column(String(50), nullable=False, index=True)
    profile_id = Column(String(50), nullable=False, index=True)
    mode = Column(String(10), nullable=False)

    # Execution details
    agent_log = Column(Text, nullable=False)
    agent_log_ref = Column(String(500))
    tools_used = Column(JSONB, nullable=False, default=list)
    outcome = Column(String(10), nullable=False)

    # Human feedback
    human_feedback = Column(Text)
    tags = Column(JSONB, nullable=False, default=list)

    # Artifact references
    artifact_refs = Column(JSONB, nullable=False, default=dict)

    # Versioning
    config_snapshot = Column(JSONB, nullable=False, default=dict)
    config_version_ref = Column(String(100))
    model_versions = Column(JSONB, nullable=False, default=dict)
    policy_hint_version = Column(String(100))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        Index("ix_episode_symbol_outcome", "symbol", "outcome"),
        Index("ix_episode_env_profile", "env_id", "profile_id"),
        UniqueConstraint("episode_id", name="uq_episode_id"),
    )

    # Relationships
    market_state = relationship("MarketStateORM", back_populates="episodes")
    proposal = relationship("TradeProposalORM", back_populates="episodes")
    result = relationship("TradeResultORM", back_populates="episodes")
    reward_signals = relationship("RewardSignalORM", back_populates="episode")


# ============================================================================
# RL Tables
# ============================================================================

class RewardSignalORM(Base):
    """RL reward signals."""
    __tablename__ = "reward_signals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    episode_id = Column(PG_UUID(as_uuid=True), ForeignKey("episodes.episode_id"), nullable=False, index=True)

    score = Column(Float, nullable=False)
    tags = Column(JSONB, nullable=False, default=list)
    policy_hints = Column(JSONB, nullable=False, default=dict)
    policy_hint_version = Column(String(100), nullable=False, index=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    episode = relationship("EpisodeORM", back_populates="reward_signals")


# ============================================================================
# Config Tables
# ============================================================================

class RiskConfigORM(Base):
    """Risk configuration."""
    __tablename__ = "risk_configs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    env_id = Column(String(50), nullable=False, index=True)
    profile_id = Column(String(50), nullable=False, index=True)

    max_daily_loss = Column(Float, nullable=False)
    max_leverage = Column(Float, nullable=False)
    max_concurrent_trades = Column(Integer, nullable=False)
    cooldown_seconds = Column(Integer, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        UniqueConstraint("env_id", "profile_id", name="uq_risk_config_env_profile"),
    )


class AgentModesConfigORM(Base):
    """Agent modes configuration."""
    __tablename__ = "agent_modes_configs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    env_id = Column(String(50), nullable=False, index=True)
    profile_id = Column(String(50), nullable=False, index=True)

    current_mode = Column(String(10), nullable=False)
    allowed_modes = Column(JSONB, nullable=False, default=list)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        UniqueConstraint("env_id", "profile_id", name="uq_agent_modes_env_profile"),
    )


class ToolsConfigORM(Base):
    """Tools configuration."""
    __tablename__ = "tools_configs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    env_id = Column(String(50), nullable=False, index=True)
    profile_id = Column(String(50), nullable=False, index=True)

    get_htf_structure = Column(Integer, nullable=False, default=1)  # SQLite compat: use 0/1 for bool
    get_ltf_microstructure = Column(Integer, nullable=False, default=1)
    kronos_predict = Column(Integer, nullable=False, default=1)
    analyze_orderflow = Column(Integer, nullable=False, default=1)
    query_memory = Column(Integer, nullable=False, default=1)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        UniqueConstraint("env_id", "profile_id", name="uq_tools_config_env_profile"),
    )


# ============================================================================
# Job Tables
# ============================================================================

class JobORM(Base):
    """Async job tracking."""
    __tablename__ = "jobs"

    job_id = Column(String(100), primary_key=True)
    job_type = Column(String(50), nullable=False, index=True)
    status = Column(String(20), nullable=False, index=True)

    input_data = Column(JSONB, nullable=False)
    output_data = Column(JSONB)
    error = Column(Text)

    trace_id = Column(String(100), index=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        Index("ix_job_type_status", "job_type", "status"),
    )
