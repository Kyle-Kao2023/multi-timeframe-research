"""
Trace ID propagation utilities.
OpenTelemetry-ready but using simple UUID-based tracing for now.
"""
from contextvars import ContextVar
from uuid import uuid4
from typing import Optional

# Context variable for trace ID
_trace_id_ctx: ContextVar[Optional[str]] = ContextVar("trace_id", default=None)


def set_trace_id(trace_id: str):
    """Set trace ID in context."""
    _trace_id_ctx.set(trace_id)


def get_trace_id() -> str:
    """Get trace ID from context or generate new one."""
    trace_id = _trace_id_ctx.get()
    if not trace_id:
        trace_id = str(uuid4())
        set_trace_id(trace_id)
    return trace_id


def generate_trace_id() -> str:
    """Generate new trace ID and set in context."""
    trace_id = str(uuid4())
    set_trace_id(trace_id)
    return trace_id


def clear_trace_id():
    """Clear trace ID from context."""
    _trace_id_ctx.set(None)
