from typing import Dict, Any, List
import json
import os

class MemoryQueryEngine:
    def __init__(self, storage_dir: str = "data/memory"):
        self.storage_dir = storage_dir
        self.episodes_file = os.path.join(storage_dir, "episodes.jsonl")

    def query_similar_episodes(self, current_state: Dict[str, Any], limit: int = 5) -> Dict[str, Any]:
        """
        Finds similar past episodes based on key features.
        MVP: Simple heuristic matching on Trend + Setup Type.
        Real: Vector similarity search.
        """
        if not os.path.exists(self.episodes_file):
            return {"win_rate": 0.0, "count": 0, "examples": []}
            
        current_trend = current_state.get('htf_block', {}).get('trend')
        
        matches = []
        with open(self.episodes_file, "r") as f:
            for line in f:
                ep = json.loads(line)
                # Simple matching logic
                ep_trend = ep['state'].get('htf_block', {}).get('trend')
                if ep_trend == current_trend:
                    matches.append(ep)
        
        if not matches:
            return {"win_rate": 0.0, "count": 0, "examples": []}
            
        # Calculate stats
        wins = sum(1 for m in matches if m['reward'] > 0)
        win_rate = wins / len(matches)
        
        return {
            "win_rate": win_rate,
            "count": len(matches),
            "examples": matches[-limit:]
        }
