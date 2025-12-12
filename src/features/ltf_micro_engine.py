import pandas as pd
from typing import Dict, Any

class LTFMicroEngine:
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe

    def analyze(self) -> Dict[str, Any]:
        """
        Analyzes the last few candles for micro-patterns.
        """
        last = self.df.iloc[-1]
        
        # Pin Bar Detection
        body_size = abs(last['close'] - last['open'])
        total_size = last['high'] - last['low']
        upper_wick = last['high'] - max(last['close'], last['open'])
        lower_wick = min(last['close'], last['open']) - last['low']
        
        is_bullish_pin = (lower_wick > 2 * body_size) and (lower_wick > upper_wick)
        is_bearish_pin = (upper_wick > 2 * body_size) and (upper_wick > lower_wick)
        
        return {
            "pattern": "bullish_pin" if is_bullish_pin else "bearish_pin" if is_bearish_pin else "neutral",
            "rejection_wick": "bottom" if is_bullish_pin else "top" if is_bearish_pin else "none"
        }
