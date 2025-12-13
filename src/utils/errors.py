"""
Custom exception classes.
"""


class TradingMVPError(Exception):
    """Base exception for all trading MVP errors."""
    pass


class OrchestrationError(TradingMVPError):
    """Error during episode orchestration."""
    pass


class MarketDataError(TradingMVPError):
    """Error fetching market data."""
    pass


class VisionParsingError(TradingMVPError):
    """Error during vision parsing."""
    pass


class AgentError(TradingMVPError):
    """Error during agent execution."""
    pass


class ExecutionError(TradingMVPError):
    """Error during trade execution."""
    pass


class MemoryError(TradingMVPError):
    """Error during memory operations."""
    pass


class ConfigError(TradingMVPError):
    """Error in configuration."""
    pass
