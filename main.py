import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from src.data.ingestion import DataIngestion
from src.brain_input.builder import BrainInputBuilder
from src.env.trading_env import TradingEnv
from src.memory.episodic_store import EpisodicStore
from src.memory.query import MemoryQueryEngine

def generate_mock_data(length=100):
    """Generates mock OHLCV data for testing."""
    dates = [datetime.now() - timedelta(minutes=15*i) for i in range(length)][::-1]
    df = pd.DataFrame({
        'timestamp': dates,
        'open': np.random.uniform(100, 200, length),
        'high': np.random.uniform(100, 200, length),
        'low': np.random.uniform(100, 200, length),
        'close': np.random.uniform(100, 200, length),
        'volume': np.random.uniform(1000, 5000, length)
    })
    # Ensure High/Low logic
    df['high'] = df[['open', 'close']].max(axis=1) + 1
    df['low'] = df[['open', 'close']].min(axis=1) - 1
    return df

from src.kronos.tokenizer import KronosTokenizer
from src.agentflow_adapter.optimizer import AgentOptimizer
from src.orderflow.engine import OrderFlowEngine

def main():
    print("Starting AI Trading Agent MVP Dry Run (V2 Hardened)...")
    
    # 1. Setup Components
    symbol = "ETHUSDT"
    # Initialize Env with Leverage
    env = TradingEnv(initial_balance=10000.0, leverage=5.0) 
    brain_builder = BrainInputBuilder(symbol)
    memory_store = EpisodicStore()
    memory_query = MemoryQueryEngine()
    
    # New Modules
    tokenizer = KronosTokenizer()
    optimizer = AgentOptimizer()
    orderflow_engine = OrderFlowEngine() 
    
    # 2. Load Data (Mocking for now)
    print("Loading Data...")
    base_df = generate_mock_data(200) 
    htf_df = generate_mock_data(50)   
    ltf_df = generate_mock_data(500)  
    
    # Fit Tokenizer
    tokenizer.fit(base_df)
    
    # 3. Simulation Loop
    print("Running Simulation Loop...")
    for i in range(50, len(base_df)):
        # Slice Data
        curr_base = base_df.iloc[:i+1]
        curr_htf = htf_df.iloc[:(i//16)+1]
        curr_ltf = ltf_df.iloc[:(i*15)+1]
        
        # Transform Data for Kronos
        tokens = tokenizer.transform(curr_base.tail(50))
        
        # Update OrderFlow
        mlofi = orderflow_engine.calculate_mlofi(levels=5, decay_factor=0.9)
        
        orderflow_state = {"mlofi": mlofi, "walls": {"bid": None, "ask": None}}
        visual_state = [{"type": "OB", "bias": "bullish"}]
        
        memory_context = {"win_rate": 0.5}
        
        # Build Brain Input
        brain_input = brain_builder.build(
            base_df=curr_base,
            htf_df=curr_htf,
            ltf_df=curr_ltf,
            orderflow_state=orderflow_state,
            visual_state=visual_state,
            memory_state=memory_context
        )
        
        # Simple Rule-based Agent
        action = 0
        trend = brain_input['htf_block']['trend']
        kronos = brain_input['kronos_block']['prediction']['direction_prob']
        
        if trend == 'bullish' and kronos > 0.6:
            action = 1
        elif trend == 'bearish' and kronos < 0.4:
            action = 2
            
        # Execute
        current_price = curr_base['close'].iloc[-1]
        timestamp = curr_base['timestamp'].iloc[-1]
        
        # Step now handles slippage internally
        obs, reward, done, info = env.step(action, current_price, timestamp)
        
        if done:
            print(f"[{timestamp}] Episode Ended: {info.get('reason')}")
            break
        
        if action != 0:
            print(f"[{timestamp}] Action: {action} | Price: {current_price:.2f} | Equity: {env.equity:.2f}")
            memory_store.save_episode(brain_input, str(action), reward, "unknown")

    print("\nSimulation Complete.")
    print(f"Final Balance: {env.balance:.2f}")
    print(f"Final Equity: {env.equity:.2f}")
    
    # Run Optimizer at end of day
    print("Running Agent Optimizer...")
    optimizer.apply_update()

if __name__ == "__main__":
    main()
