import pandas as pd
import numpy as np
from typing import List, Dict, Any

class OBFVGEngine:
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()

    def detect_all(self) -> Dict[str, List[Dict[str, Any]]]:
        return {
            "ob": self._detect_order_blocks(),
            "fvg": self._detect_fvgs()
        }

    def _detect_fvgs(self) -> List[Dict[str, Any]]:
        """
        Detects Fair Value Gaps.
        Bullish FVG: Low of candle i-2 > High of candle i
        Bearish FVG: High of candle i-2 < Low of candle i
        """
        fvgs = []
        for i in range(2, len(self.df)):
            curr = self.df.iloc[i]
            prev_2 = self.df.iloc[i-2]
            
            # Bullish FVG
            if prev_2['high'] < curr['low']:
                fvgs.append({
                    "type": "bullish",
                    "top": curr['low'],
                    "bottom": prev_2['high'],
                    "index": i,
                    "timestamp": curr['timestamp']
                })
            
            # Bearish FVG
            if prev_2['low'] > curr['high']:
                fvgs.append({
                    "type": "bearish",
                    "top": prev_2['low'],
                    "bottom": curr['high'],
                    "index": i,
                    "timestamp": curr['timestamp']
                })
        return fvgs

    def _detect_order_blocks(self) -> List[Dict[str, Any]]:
        """
        Simplified Order Block detection.
        Bullish OB: Last bearish candle before a strong move up (break of structure).
        Bearish OB: Last bullish candle before a strong move down.
        """
        # This is a simplified logic. Real OB detection requires identifying BOS (Break of Structure).
        # For MVP, we look for a sequence: Bearish -> Bullish Engulfing -> Continuation
        obs = []
        # Placeholder logic for MVP structure
        return obs
