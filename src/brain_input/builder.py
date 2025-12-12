from typing import Dict, Any
from datetime import datetime
import pandas as pd

# Import all engines
from ..features.base_tf_engine import BaseTFFeatureEngine
from ..features.htf_context_engine import HTFContextEngine
from ..features.ltf_micro_engine import LTFMicroEngine
from ..orderflow.engine import OrderFlowEngine
from ..kronos.engine import KronosEngine
from ..vision.tv_indicator_detector import TVIndicatorDetector
from ..mtf_tools.service import MTFQueryService

class BrainInputBuilder:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.kronos = KronosEngine()
        self.vision = TVIndicatorDetector()
        # Note: Other engines need data instance per step, so we init them in build() or pass data in.

    def build(self, 
              base_df: pd.DataFrame, 
              htf_df: pd.DataFrame, 
              ltf_df: pd.DataFrame,
              orderflow_state: Dict[str, Any],
              visual_state: Dict[str, Any],
              memory_state: Dict[str, Any]) -> Dict[str, Any]:
        
        # 1. Calculate Features
        base_engine = BaseTFFeatureEngine(base_df)
        base_engine.calculate_all()
        base_feats = base_engine.get_latest_features()
        # Add close price for context
        base_feats['close'] = base_df['close'].iloc[-1]
        
        htf_engine = HTFContextEngine(htf_df)
        htf_feats = htf_engine.analyze()
        
        ltf_engine = LTFMicroEngine(ltf_df)
        ltf_feats = ltf_engine.analyze()
        
        # 2. Get Kronos Prediction
        kronos_block = self.kronos.get_kronos_block(base_df)
        
        # 3. Assemble Partial State (for MTF Tools)
        partial_state = {
            "base_tf_block": base_feats,
            "htf_block": htf_feats,
            "ltf_block": ltf_feats
        }
        
        # 4. Final Assembly
        brain_input = {
            "meta": {
                "symbol": self.symbol,
                "timestamp": datetime.now().isoformat(),
                "mode": "dry_run"
            },
            "base_tf_block": base_feats,
            "htf_block": htf_feats,
            "ltf_block": ltf_feats,
            "orderflow_block": orderflow_state,
            "kronos_block": kronos_block,
            "visual_block": visual_state,
            "memory_block": memory_state
        }
        
        return brain_input
