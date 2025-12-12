from dataclasses import dataclass, field
from typing import List, Tuple, Optional
from datetime import datetime
import pandas as pd

@dataclass
class Candle:
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float
    
    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "open": self.open,
            "high": self.high,
            "low": self.low,
            "close": self.close,
            "volume": self.volume
        }

@dataclass
class OrderBookLevel:
    price: float
    size: float

@dataclass
class OrderBook:
    timestamp: datetime
    symbol: str
    bids: List[OrderBookLevel]  # Sorted High to Low
    asks: List[OrderBookLevel]  # Sorted Low to High
    
    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "symbol": self.symbol,
            "bids": [{"price": b.price, "size": b.size} for b in self.bids],
            "asks": [{"price": a.price, "size": a.size} for a in self.asks]
        }

@dataclass
class Trade:
    timestamp: datetime
    symbol: str
    price: float
    size: float
    side: str  # 'buy' or 'sell'
    is_buyer_maker: bool

@dataclass
class MarketSnapshot:
    """
    A unified snapshot of the market at a specific time.
    Contains the latest Candle (for base TF), OrderBook, and recent Trades.
    """
    timestamp: datetime
    symbol: str
    base_candle: Optional[Candle] = None
    orderbook: Optional[OrderBook] = None
    recent_trades: List[Trade] = field(default_factory=list)
