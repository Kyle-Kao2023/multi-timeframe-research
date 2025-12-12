import json
import os
from typing import Dict, Any
from datetime import datetime
import pandas as pd

class EpisodicStore:
    def __init__(self, storage_dir: str = "data/memory"):
        self.storage_dir = storage_dir
        if not os.path.exists(storage_dir):
            os.makedirs(storage_dir)
        self.episodes_file = os.path.join(storage_dir, "episodes.jsonl")

    def save_episode(self, brain_input: Dict[str, Any], action: str, reward: float, outcome: str):
        """
        Saves a completed episode to disk (and eventually GraphRAG).
        """
        episode = {
            "id": f"ep_{int(datetime.now().timestamp())}",
            "timestamp": datetime.now().isoformat(),
            "state": brain_input, # Full state
            "action": action,
            "reward": reward,
            "outcome": outcome
        }
        
        def json_serial(obj):
            """JSON serializer for objects not serializable by default json code"""
            if isinstance(obj, (datetime, pd.Timestamp)):
                return obj.isoformat()
            raise TypeError(f"Type {type(obj)} not serializable")

        with open(self.episodes_file, "a") as f:
            f.write(json.dumps(episode, default=json_serial) + "\n")
            
        # TODO: Index into GraphRAG here
        # self.graph_client.add_node(...)
