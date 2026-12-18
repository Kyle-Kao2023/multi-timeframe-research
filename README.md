# Multi-timeframe trading research

This prototype follows a trade from market observation through a proposed order, a simulated fill and an episode record. The research question is how to preserve enough context to review a decision after the trade.

## Trace an episode

1. Inspect the [feature engines](src/features/) for higher-timeframe context, lower-timeframe price action and volume. The [input builder](src/brain_input/builder.py) brings these inputs together.
2. Follow the [episode orchestrator](src/orchestrator/episode.py) through market state construction, proposal generation, dry-run execution and reward evaluation.
3. Inspect the [domain objects](src/models/domain.py) and [replay API](src/api/replay.py) to see how a proposal, its outcome and model versions are represented.

The feature code and the API simulation are separate paths. The [perception service](src/services/perception.py) currently uses simulated market data and order flow.

## Models and evaluation

| Component | Current behavior |
| --- | --- |
| [Kronos](src/adapters/kronos.py) | Generates a deterministic 128-element vector and example forecasts. No checkpoint is loaded. |
| [YOLOv8](src/adapters/vision.py) | Returns sample chart features. The separate [indicator detector](src/vision/tv_indicator_detector.py) uses color ranges. |
| [AgentFlow](src/adapters/agent_flow.py) | Returns a predetermined trade proposal. The label `gpt-4-stub` identifies a fixture, with no GPT-4 request. |
| [Reinforcement learning](src/services/rl.py) | Provides mock rewards and policy hints. No trained policy is evaluated. |

The [execution simulator](src/services/execution.py) fixes entry at 50,000 and exit at 50,500 for 0.1 units. Gross profit is 50. Two charges of 5 for slippage and 2.5 for fees leave **35**. This example checks the accounting arithmetic. It provides no evidence of a trading edge.

## Local API

Use Python 3.11, Poetry and a local PostgreSQL database. Run these commands from the repository root, then configure the database URL in your local `.env` before starting the server.

```bash
poetry install --no-root --with dev
cp .env.example .env
```

```bash
poetry run uvicorn src.main:app --reload
poetry run pytest tests
```

Run tests in a separate terminal. The [FastAPI entry point](src/main.py) initializes the database at startup. The standalone root demo imports `src.env.trading_env` and `src.kronos.tokenizer`, which are absent from this checkout.
