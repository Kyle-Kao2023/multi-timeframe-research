import pandas as pd
import numpy as np
from typing import Dict, Any

class BaseTFFeatureEngine:
    def __init__(self, dataframe: pd.DataFrame):
        """
        dataframe: Must contain 'open', 'high', 'low', 'close', 'volume' columns.
        """
        self.df = dataframe.copy()
        self._validate_data()

    def _validate_data(self):
        required = ['open', 'high', 'low', 'close']
        if not all(col in self.df.columns for col in required):
            raise ValueError(f"DataFrame missing required columns: {required}")

    def calculate_all(self) -> pd.DataFrame:
        """
        Calculates all base features and returns the enriched DataFrame.
        """
        self._calc_ma_ribbon()
        self._calc_bollinger_bands()
        self._calc_cci()
        self._calc_pivots()
        self._calc_market_structure()
        return self.df

    def _calc_ma_ribbon(self):
        # Simple MA Ribbon
        self.df['sma_20'] = self.df['close'].rolling(window=20).mean()
        self.df['sma_50'] = self.df['close'].rolling(window=50).mean()
        self.df['sma_200'] = self.df['close'].rolling(window=200).mean()
        
        # Trend bias
        self.df['trend_bias'] = np.where(
            (self.df['sma_20'] > self.df['sma_50']) & (self.df['sma_50'] > self.df['sma_200']), 
            'bullish',
            np.where(
                (self.df['sma_20'] < self.df['sma_50']) & (self.df['sma_50'] < self.df['sma_200']),
                'bearish',
                'neutral'
            )
        )

    def _calc_bollinger_bands(self, window=20, num_std=2):
        rolling_mean = self.df['close'].rolling(window=window).mean()
        rolling_std = self.df['close'].rolling(window=window).std()
        
        self.df['bb_upper'] = rolling_mean + (rolling_std * num_std)
        self.df['bb_lower'] = rolling_mean - (rolling_std * num_std)
        self.df['bb_width'] = (self.df['bb_upper'] - self.df['bb_lower']) / rolling_mean

    def _calc_cci(self, window=20):
        tp = (self.df['high'] + self.df['low'] + self.df['close']) / 3
        sma = tp.rolling(window=window).mean()
        mad = (tp - sma).abs().rolling(window=window).mean()
        self.df['cci'] = (tp - sma) / (0.015 * mad)

    def _calc_pivots(self):
        # Standard Pivot Points (using previous candle)
        # Note: For intraday, usually calculated on Daily candles. 
        # Here we calculate a rolling pivot for local context if needed, 
        # but typically this should be injected from HTF engine.
        # We will implement a simple local pivot high/low detection here.
        
        window = 5
        self.df['pivot_high'] = self.df['high'].rolling(window=window*2+1, center=True).max() == self.df['high']
        self.df['pivot_low'] = self.df['low'].rolling(window=window*2+1, center=True).min() == self.df['low']

    def _calc_market_structure(self):
        # Identify Higher Highs (HH), Lower Lows (LL) based on pivots
        # This is a simplified vector implementation. 
        # Real structure requires iterating pivots.
        pass

    def get_latest_features(self) -> Dict[str, Any]:
        """
        Returns the feature set for the last closed candle.
        """
        last = self.df.iloc[-1]
        return {
            "trend_bias": last.get('trend_bias', 'neutral'),
            "cci": last.get('cci', 0),
            "bb_width": last.get('bb_width', 0),
            "close_vs_sma200": "above" if last['close'] > last.get('sma_200', 0) else "below",
            "is_pivot_high": bool(last.get('pivot_high', False)),
            "is_pivot_low": bool(last.get('pivot_low', False))
        }
