"""
FastAPI dependencies for request handling.
Provides DB sessions, trace ID propagation, etc.
"""
from typing import AsyncGenerator
from uuid import uuid4
from fastapi import Header, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.session import get_session
from src.config.logging import get_logger

logger = get_logger(__name__)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Get async database session."""
    async for session in get_session():
        yield session


async def get_trace_id(x_trace_id: str = Header(None)) -> str:
    """
    Get or generate trace ID for request tracing.
    OpenTelemetry-ready but currently using simple UUID.
    """
    if x_trace_id:
        return x_trace_id
    return str(uuid4())


def log_request(trace_id: str, endpoint: str, **kwargs):
    """Structured request logging."""
    logger.info(
        "api_request",
        extra={
            "trace_id": trace_id,
            "endpoint": endpoint,
            **kwargs
        }
    )


def log_response(trace_id: str, endpoint: str, status: str, **kwargs):
    """Structured response logging."""
    logger.info(
        "api_response",
        extra={
            "trace_id": trace_id,
            "endpoint": endpoint,
            "status": status,
            **kwargs
        }
    )
