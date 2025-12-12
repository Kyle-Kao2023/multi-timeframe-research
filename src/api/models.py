from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class MarketData(BaseModel):
    symbol: str
    price: float
    timestamp: datetime

class AnalysisRequest(BaseModel):
    symbol: str
    timeframe: str = "15m"

class TradeRequest(BaseModel):
    symbol: str
    action: int # 1=Buy, 2=Sell, 3=Close
    quantity: float = 1.0

class SystemStatus(BaseModel):
    status: str
    active_symbol: str
    balance: float
    equity: float
    position_size: float
    uptime_seconds: float
