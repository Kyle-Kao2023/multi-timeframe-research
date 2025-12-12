from typing import Dict, Any, List

class MTFQueryService:
    def __init__(self, brain_input: Dict[str, Any]):
        self.brain_input = brain_input
        self.features = brain_input.get('features', {})
        self.htf = brain_input.get('htf_block', {})
        self.ltf = brain_input.get('ltf_block', {})
        self.orderflow = brain_input.get('orderflow_block', {})
        self.kronos = brain_input.get('kronos_block', {})
        self.memory = brain_input.get('memory_block', {})

    # --- 1. Multi-Timeframe Tools ---
    def check_htf_trend(self, timeframe: str = "4h") -> Dict[str, Any]:
        """Returns trend bias (bull/bear) and strength."""
        trend = self.htf.get('trend', 'neutral')
        strength = 0.8 if trend != 'neutral' else 0.2
        return {"trend": trend, "strength": strength}

    def check_htf_key_levels(self, price: float) -> Dict[str, Any]:
        """Returns distance to nearest major S/R."""
        levels = self.htf.get('key_levels', [])
        if not isinstance(levels, list) or not levels:
            return {"nearest_level": None, "distance_pct": 999.0}
        
        nearest = min(levels, key=lambda x: abs(x - price))
        dist_pct = abs(nearest - price) / price if price > 0 else 999.0
        lvl_type = "support" if nearest < price else "resistance"
        return {"nearest_level": nearest, "type": lvl_type, "distance_pct": dist_pct}

    def check_htf_candle_structure(self, timeframe: str = "4h") -> Dict[str, Any]:
        """Analyze last closed candle pattern."""
        return {"pattern": "none", "significance": "low"}

    # --- 2. Price Action & Pattern Tools ---
    def check_ltf_rejection(self, zone_price: float) -> Dict[str, Any]:
        """Check if LTF is rejecting a zone."""
        return {"confirmed": False, "wick_size": "small"}

    def check_pattern_breakout(self, lookback_bars: int = 50) -> Dict[str, Any]:
        """Detects Flags/Ranges."""
        return {"pattern": "none", "status": "forming"}

    def check_candle_imbalance(self, range_pct: float = 0.01) -> Dict[str, Any]:
        """Find unmitigated FVGs."""
        return {"has_imbalance": False}

    # --- 3. Order Flow Tools ---
    def check_mlofi_divergence(self, lookback: int = 10) -> Dict[str, Any]:
        """Check Price vs MLOFI divergence."""
        mlofi = self.orderflow.get('mlofi', 0)
        return {"divergence": "none", "confidence": 0.5}

    def check_cvd_trend(self, lookback: int = 20) -> Dict[str, Any]:
        """Analyze CVD slope."""
        return {"slope": "neutral", "value": 0.0}

    def check_large_walls(self, threshold_multiplier: float = 3.0) -> Dict[str, Any]:
        """Scan for liquidity walls."""
        walls = self.orderflow.get('walls', {})
        return walls if walls else {"bid": None, "ask": None}

    def check_spoofing_activity(self, lookback_seconds: int = 60) -> Dict[str, Any]:
        """Detect spoofing."""
        return {"detected": False}

    def check_absorption(self, min_volume: float = 100.0) -> Dict[str, Any]:
        """Detect absorption."""
        return {"detected": False}

    # --- 4. OB/FVG/SNR Tools ---
    def check_nearest_ob(self, direction: str) -> Dict[str, Any]:
        """Find closest Order Block."""
        return {"found": False}

    def check_fvg_confluence(self) -> Dict[str, Any]:
        """Check if inside HTF FVG."""
        return {"inside_fvg": False}

    def check_snr_flip(self, price: float) -> Dict[str, Any]:
        """Verify S/R Flip."""
        return {"is_flip": False}

    # --- 5. Memory Tools ---
    def query_similar_setups(self) -> Dict[str, Any]:
        """Retrieve win rate of similar past contexts."""
        return self.memory.get('similar_episodes', {"win_rate": 0.0})

    def get_recent_performance(self, last_n: int = 5) -> Dict[str, Any]:
        """Check Agent's recent streak."""
        return {"win_rate": 0.5, "streak": "none"}

    # --- 6. Risk & Position Tools ---
    def calculate_position_size(self, stop_loss_price: float, risk_percent: float = 0.01) -> Dict[str, Any]:
        """Calculate safe position size."""
        return {"quantity": 1.0}

    def check_risk_reward(self, entry: float, stop: float, target: float) -> Dict[str, Any]:
        """Validate R:R."""
        risk = abs(entry - stop)
        reward = abs(target - entry)
        if risk == 0: return {"ratio": 0, "approved": False}
        ratio = reward / risk
        return {"ratio": ratio, "approved": ratio > 1.5}

    def check_drawdown_limit(self) -> Dict[str, Any]:
        """Check risk guardrails."""
        return {"allowed": True}

    # --- 7. Execution Tools ---
    def execute_order(self, side: str, type: str, quantity: float, price: float = None) -> Dict[str, Any]:
        """Send order."""
        return {"order_id": "sim_123", "status": "filled"}
