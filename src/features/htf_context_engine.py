import pandas as pd
from typing import Dict, Any
from .base_tf_engine import BaseTFFeatureEngine
from .ob_fvg_engine import OBFVGEngine

class HTFContextEngine:
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        self.base_engine = BaseTFFeatureEngine(dataframe)
        self.ob_engine = OBFVGEngine(dataframe)

    def analyze(self) -> Dict[str, Any]:
        """
        Returns the HTF context: Trend, Key Levels, Active OBs.
        """
        # Calculate base indicators on HTF data
        self.base_engine.calculate_all()
        latest_base = self.base_engine.get_latest_features()
        
        # Detect OBs and FVGs
        structure = self.ob_engine.detect_all()
        
        # Determine Macro Trend
        # Simple logic: Close > SMA 200 = Bullish
        trend = "bullish" if latest_base['close_vs_sma200'] == "above" else "bearish"
        
        return {
            "trend": trend,
            "bias": latest_base['trend_bias'],
            "active_fvgs": structure['fvg'][-3:], # Return last 3 FVGs
            "key_levels": {
                "sma_200": self.df['sma_200'].iloc[-1] if 'sma_200' in self.df else None,
                "daily_open": self.df['open'].iloc[-1] # Simplified
            }
        }
