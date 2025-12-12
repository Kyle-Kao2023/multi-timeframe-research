from typing import Dict, Any, List
from ..env.trading_env import TradingEnv
from ..mtf_tools.service import MTFQueryService

class AgentTools:
    def __init__(self, env: TradingEnv, mtf_service: MTFQueryService):
        self.env = env
        self.mtf = mtf_service

    def get_tools(self) -> List[Dict[str, Any]]:
        """
        Returns a list of tool definitions for AgentFlow.
        """
        return [
            # 1. Multi-TF
            {"name": "check_htf_trend", "description": "Get HTF trend bias.", "parameters": {"timeframe": "string"}},
            {"name": "check_htf_key_levels", "description": "Find nearest S/R.", "parameters": {"price": "float"}},
            {"name": "check_htf_candle_structure", "description": "Analyze HTF candle.", "parameters": {"timeframe": "string"}},
            
            # 2. Price Action
            {"name": "check_ltf_rejection", "description": "Check LTF wicks.", "parameters": {"zone_price": "float"}},
            {"name": "check_pattern_breakout", "description": "Detect patterns.", "parameters": {"lookback_bars": "int"}},
            {"name": "check_candle_imbalance", "description": "Find FVGs.", "parameters": {"range_pct": "float"}},
            
            # 3. Order Flow
            {"name": "check_mlofi_divergence", "description": "Check MLOFI div.", "parameters": {"lookback": "int"}},
            {"name": "check_cvd_trend", "description": "Analyze CVD.", "parameters": {"lookback": "int"}},
            {"name": "check_large_walls", "description": "Scan for walls.", "parameters": {"threshold_multiplier": "float"}},
            {"name": "check_spoofing_activity", "description": "Detect spoofing.", "parameters": {"lookback_seconds": "int"}},
            {"name": "check_absorption", "description": "Detect absorption.", "parameters": {"min_volume": "float"}},
            
            # 4. OB/FVG
            {"name": "check_nearest_ob", "description": "Find OB.", "parameters": {"direction": "string"}},
            {"name": "check_fvg_confluence", "description": "Check HTF FVG.", "parameters": {}},
            {"name": "check_snr_flip", "description": "Verify S/R Flip.", "parameters": {"price": "float"}},
            
            # 5. Memory
            {"name": "query_similar_setups", "description": "Get past win rate.", "parameters": {}},
            {"name": "get_recent_performance", "description": "Check streak.", "parameters": {"last_n": "int"}},
            
            # 6. Risk
            {"name": "calculate_position_size", "description": "Calc size.", "parameters": {"stop_loss_price": "float", "risk_percent": "float"}},
            {"name": "check_risk_reward", "description": "Validate R:R.", "parameters": {"entry": "float", "stop": "float", "target": "float"}},
            {"name": "check_drawdown_limit", "description": "Check guardrails.", "parameters": {}},
            
            # 7. Execution
            {"name": "execute_order", "description": "Send order.", "parameters": {"side": "string", "type": "string", "quantity": "float"}}
        ]

    def execute_tool(self, tool_name: str, params: Dict[str, Any]) -> Any:
        """
        Dispatcher for tool execution.
        """
        # 1. Multi-TF
        if tool_name == "check_htf_trend": return self.mtf.check_htf_trend(params.get('timeframe', '4h'))
        if tool_name == "check_htf_key_levels": return self.mtf.check_htf_key_levels(params['price'])
        if tool_name == "check_htf_candle_structure": return self.mtf.check_htf_candle_structure(params.get('timeframe', '4h'))
        
        # 2. Price Action
        if tool_name == "check_ltf_rejection": return self.mtf.check_ltf_rejection(params['zone_price'])
        if tool_name == "check_pattern_breakout": return self.mtf.check_pattern_breakout(params.get('lookback_bars', 50))
        if tool_name == "check_candle_imbalance": return self.mtf.check_candle_imbalance(params.get('range_pct', 0.01))
        
        # 3. Order Flow
        if tool_name == "check_mlofi_divergence": return self.mtf.check_mlofi_divergence(params.get('lookback', 10))
        if tool_name == "check_cvd_trend": return self.mtf.check_cvd_trend(params.get('lookback', 20))
        if tool_name == "check_large_walls": return self.mtf.check_large_walls(params.get('threshold_multiplier', 3.0))
        if tool_name == "check_spoofing_activity": return self.mtf.check_spoofing_activity(params.get('lookback_seconds', 60))
        if tool_name == "check_absorption": return self.mtf.check_absorption(params.get('min_volume', 100.0))
        
        # 4. OB/FVG
        if tool_name == "check_nearest_ob": return self.mtf.check_nearest_ob(params['direction'])
        if tool_name == "check_fvg_confluence": return self.mtf.check_fvg_confluence()
        if tool_name == "check_snr_flip": return self.mtf.check_snr_flip(params['price'])
        
        # 5. Memory
        if tool_name == "query_similar_setups": return self.mtf.query_similar_setups()
        if tool_name == "get_recent_performance": return self.mtf.get_recent_performance(params.get('last_n', 5))
        
        # 6. Risk
        if tool_name == "calculate_position_size": return self.mtf.calculate_position_size(params['stop_loss_price'], params.get('risk_percent', 0.01))
        if tool_name == "check_risk_reward": return self.mtf.check_risk_reward(params['entry'], params['stop'], params['target'])
        if tool_name == "check_drawdown_limit": return self.mtf.check_drawdown_limit()
        
        # 7. Execution
        if tool_name == "execute_order": return self.mtf.execute_order(params['side'], params['type'], params['quantity'])
            
        return {"error": f"Tool '{tool_name}' not found"}
