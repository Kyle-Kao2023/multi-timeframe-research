from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import asyncio
import json
from datetime import datetime
import uvicorn

# Import Backend Modules
from ..data.ingestion import DataIngestion
from ..brain_input.builder import BrainInputBuilder
from ..env.trading_env import TradingEnv
from ..agentflow_adapter.tools import AgentTools
from ..mtf_tools.service import MTFQueryService
from ..memory.episodic_store import EpisodicStore
from .models import MarketData, AnalysisRequest, TradeRequest, SystemStatus

app = FastAPI(title="AI Trading Northstar API", version="0.1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global State (Singleton for MVP)
class SystemState:
    def __init__(self):
        self.symbol = "ETHUSDT"
        self.env = TradingEnv(initial_balance=10000.0, leverage=5.0)
        self.brain_builder = BrainInputBuilder(self.symbol)
        self.memory_store = EpisodicStore()
        self.active_connections: List[WebSocket] = []
        self.is_running = False

state = SystemState()

# --- WebSocket Manager ---
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: Dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

# --- Routes ---

@app.get("/")
async def root():
    return {"message": "AI Trading Northstar API is running"}

@app.get("/status", response_model=SystemStatus)
async def get_status():
    return SystemStatus(
        status="running" if state.is_running else "idle",
        active_symbol=state.symbol,
        balance=state.env.balance,
        equity=state.env.equity,
        position_size=state.env.position['size'],
        uptime_seconds=0.0 # Placeholder
    )

@app.post("/analyze")
async def trigger_analysis(request: AnalysisRequest):
    """
    Manually trigger an analysis cycle (Brain Input Build).
    In a real loop, this happens automatically.
    """
    # Mock Data Fetch (Replace with Live Data later)
    # For MVP API, we just return a mock structure to prove connectivity
    return {
        "symbol": request.symbol,
        "timestamp": datetime.now().isoformat(),
        "decision": "WAIT",
        "reasoning": "Market is choppy, waiting for breakout."
    }

@app.post("/trade")
async def execute_trade(request: TradeRequest):
    """
    Execute a trade via the Env.
    """
    # Mock Price
    current_price = 2000.0 
    timestamp = datetime.now()
    
    obs, reward, done, info = state.env.step(request.action, current_price, timestamp)
    
    # Broadcast update
    await manager.broadcast({
        "type": "trade_executed",
        "data": {
            "action": request.action,
            "price": current_price,
            "pnl": state.env.equity - state.env.initial_balance
        }
    })
    
    return {"status": "executed", "info": info, "new_balance": state.env.balance}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Echo for now, or listen for commands
            data = await websocket.receive_text()
            await websocket.send_text(f"Message received: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# --- Background Loop (Simulation) ---
async def background_market_simulation():
    """
    Simulates market ticks to push to Frontend.
    """
    price = 2000.0
    while True:
        if state.is_running:
            import random
            price += random.uniform(-1, 1)
            await manager.broadcast({
                "type": "market_tick",
                "data": {
                    "symbol": state.symbol,
                    "price": price,
                    "timestamp": datetime.now().isoformat()
                }
            })
        await asyncio.sleep(1)

@app.on_event("startup")
async def startup_event():
    state.is_running = True
    asyncio.create_task(background_market_simulation())

def start():
    """Entry point for poetry run"""
    uvicorn.run("src.api.server:app", host="0.0.0.0", port=8000, reload=True)
