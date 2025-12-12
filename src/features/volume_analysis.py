import pandas as pd
import numpy as np
from typing import Dict, Any

class VolumeAnalysisEngine:
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()

    def calculate_all(self) -> pd.DataFrame:
        self._calc_volume_ma()
        self._calc_obv()
        # self._calc_divergence() # Requires oscillator
        return self.df

    def _calc_volume_ma(self, window=20):
        self.df['vol_ma'] = self.df['volume'].rolling(window=window).mean()
        self.df['vol_spike'] = self.df['volume'] > (self.df['vol_ma'] * 2)

    def _calc_obv(self):
        self.df['obv'] = (np.sign(self.df['close'].diff()) * self.df['volume']).fillna(0).cumsum()

    def get_latest_features(self) -> Dict[str, Any]:
        last = self.df.iloc[-1]
        return {
            "vol_spike": bool(last.get('vol_spike', False)),
            "obv_trend": "up" if last.get('obv', 0) > self.df['obv'].iloc[-20:].mean() else "down" # Simple OBV trend
        }
