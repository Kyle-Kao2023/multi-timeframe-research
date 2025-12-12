import pandas as pd
import numpy as np
from typing import List, Dict, Any
from ..data.structures import OrderBook, Trade

class OrderFlowEngine:
    def __init__(self):
        self.cvd = 0.0
        self.trades_buffer: List[Trade] = []
        self.orderbook_history: List[OrderBook] = []

    def calculate_mlofi(self, levels=5, decay_factor=0.9) -> float:
        """
        Calculates Weighted Multi-level Order Flow Imbalance (MLOFI).
        Weights decay as levels get deeper (e.g., L1 > L2 > ...).
        Also applies time decay to the historical state.
        """
        if not self.orderbook_history:
            return 0.0
        
        ob = self.orderbook_history[-1]
        
        # Level Weights (Linear decay: 1.0, 0.8, 0.6...)
        weights = [max(0.1, 1.0 - (i * 0.2)) for i in range(levels)]
        
        weighted_bid_vol = 0.0
        weighted_ask_vol = 0.0
        
        for i in range(min(levels, len(ob.bids), len(ob.asks))):
            weighted_bid_vol += ob.bids[i].size * weights[i]
            weighted_ask_vol += ob.asks[i].size * weights[i]
            
        total_vol = weighted_bid_vol + weighted_ask_vol
        if total_vol == 0:
            return 0.0
            
        current_imbalance = (weighted_bid_vol - weighted_ask_vol) / total_vol
        
        # Apply Time Decay to smooth the signal (EMA-like)
        # self.mlofi_state is assumed to be tracked, if not we just return current
        # For MVP statelessness, we'll just return the current weighted value
        # In a stateful engine,: self.state = (self.state * decay) + (current * (1-decay))
        
        return current_imbalance

    def update_trades(self, trades: List[Trade]):
        """
        Updates CVD based on new trades with decay.
        """
        # Decay previous CVD slightly to represent "recent" pressure
        self.cvd *= 0.99 
        
        for trade in trades:
            # Aggressive Buy: is_buyer_maker = False
            # Aggressive Sell: is_buyer_maker = True
            volume = trade.size * trade.price
            if trade.is_buyer_maker:
                self.cvd -= volume # Sell
            else:
                self.cvd += volume # Buy
        self.trades_buffer.extend(trades)

    def detect_walls(self, threshold_multiplier=3.0) -> Dict[str, Any]:
        """
        Detects large resting orders (Walls).
        """
        if not self.orderbook_history:
            return {"bid_wall": None, "ask_wall": None}
            
        ob = self.orderbook_history[-1]
        
        # Calculate average size
        avg_bid_size = np.mean([b.size for b in ob.bids])
        avg_ask_size = np.mean([a.size for a in ob.asks])
        
        bid_wall = next((b for b in ob.bids if b.size > avg_bid_size * threshold_multiplier), None)
        ask_wall = next((a for a in ob.asks if a.size > avg_ask_size * threshold_multiplier), None)
        
        return {
            "bid_wall": {"price": bid_wall.price, "size": bid_wall.size} if bid_wall else None,
            "ask_wall": {"price": ask_wall.price, "size": ask_wall.size} if ask_wall else None
        }

    def detect_spoofing(self) -> List[Dict[str, Any]]:
        """
        Detects if a wall disappeared without being filled.
        """
        # Requires comparing previous OB with current OB and Trades.
        # Simplified logic for MVP: Check if a large level vanished.
        if len(self.orderbook_history) < 2:
            return []
            
        prev_ob = self.orderbook_history[-2]
        curr_ob = self.orderbook_history[-1]
        
        # TODO: Implement full spoofing logic matching trades against OB changes
        return []

    def get_state(self) -> Dict[str, Any]:
        walls = self.detect_walls()
        return {
            "cvd": self.cvd,
            "mlofi": self.calculate_mlofi(),
            "bid_wall": walls['bid_wall'],
            "ask_wall": walls['ask_wall']
        }
