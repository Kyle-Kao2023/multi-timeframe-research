import json
import os
from typing import Dict, Any, List
import pandas as pd

class AgentOptimizer:
    def __init__(self, history_file: str = "data/memory/episodes.jsonl"):
        self.history_file = history_file

    def analyze_history(self) -> Dict[str, Any]:
        """
        Analyzes past episodes to find weaknesses.
        """
        if not os.path.exists(self.history_file):
            return {"status": "no_data"}
            
        episodes = []
        with open(self.history_file, 'r') as f:
            for line in f:
                episodes.append(json.loads(line))
                
        if not episodes:
            return {"status": "no_data"}
            
        df = pd.DataFrame(episodes)
        
        # Simple Analysis: Win Rate by Trend
        # In a real system, this would use LLM to analyze "reasoning" vs "outcome"
        win_rate = df[df['reward'] > 0].shape[0] / len(df)
        avg_pnl = df['reward'].mean()
        
        # Identify "Pain Points"
        # e.g., High loss rate when trend is neutral
        weaknesses = []
        if win_rate < 0.4:
            weaknesses.append("Overall win rate is low.")
            
        return {
            "win_rate": win_rate,
            "avg_pnl": avg_pnl,
            "weaknesses": weaknesses,
            "sample_size": len(df)
        }

    def suggest_prompt_updates(self, analysis: Dict[str, Any]) -> str:
        """
        Generates a new system prompt based on analysis.
        """
        base_instruction = "You are an expert Trading Planner."
        
        improvements = []
        if "Overall win rate is low." in analysis.get('weaknesses', []):
            improvements.append("BE MORE CONSERVATIVE. Wait for stronger confluence.")
            
        if not improvements:
            return "No changes needed."
            
        new_prompt = f"{base_instruction}\n\nUPDATED INSTRUCTIONS:\n" + "\n".join(improvements)
        return new_prompt

    def apply_update(self):
        """
        Writes the new prompt to a config file.
        """
        analysis = self.analyze_history()
        if analysis.get('status') == 'no_data':
            print("Optimizer: No data to analyze.")
            return
            
        new_prompt = self.suggest_prompt_updates(analysis)
        if new_prompt == "No changes needed.":
            print("Optimizer: Performance is good. No changes.")
            return
            
        # Save to a file that the AgentAdapter reads
        with open("src/agentflow_adapter/config/dynamic_prompt.txt", "w") as f:
            f.write(new_prompt)
        print(f"Optimizer: Updated system prompt based on {analysis['sample_size']} trades.")
