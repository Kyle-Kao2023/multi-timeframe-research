import os
import cv2
import numpy as np
from typing import Dict, List, Optional

class MultiTFCapture:
    def __init__(self, screenshot_dir: str = "data/screenshots"):
        self.screenshot_dir = screenshot_dir
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)

    def capture_all(self, symbol: str) -> Dict[str, np.ndarray]:
        """
        Captures or loads screenshots for all required timeframes.
        Returns a dictionary: { "15m": img_array, "1h": img_array, ... }
        """
        timeframes = ["1m", "5m", "15m", "1h", "4h", "1d"]
        captures = {}
        
        for tf in timeframes:
            img = self._capture_single(symbol, tf)
            if img is not None:
                captures[tf] = img
            else:
                # print(f"Warning: No screenshot found for {symbol} {tf}")
                pass
                
        return captures

    def _capture_single(self, symbol: str, timeframe: str) -> Optional[np.ndarray]:
        """
        Internal method to get a single screenshot.
        In a real deployment, this would interface with a browser automation tool (Selenium/Playwright).
        For MVP, we load from a local directory.
        """
        # Expected filename format: ETHUSDT_15m.png
        filename = f"{symbol}_{timeframe}.png"
        path = os.path.join(self.screenshot_dir, filename)
        
        if os.path.exists(path):
            return cv2.imread(path)
        return None
