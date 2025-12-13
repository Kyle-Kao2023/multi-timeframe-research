# 🤖 AI Trading MVP - AgentFlow Edition Backend

> Implementation-ready backend skeleton for an AI-powered trading system

## 📖 Overview

This is the **backend skeleton** for an AI Trading MVP that behaves like a human trader. It integrates:

- **Perception Layer**: Chart vision parsing, multi-timeframe OHLCV, orderflow analysis, Kronos time-series prediction
- **Reasoning Layer (AgentFlow)**: LLM-based agent with tool calling for market analysis and trade proposals
- **Execution Layer**: Dry-run trade simulator with slippage, fees, and liquidation modeling
- **GraphRAG Memory**: Episode storage for long-term learning and pattern recognition
- **RL Layer**: Reward signal generation and policy hints injection

## 🎯 Current Status

**This is a SKELETON** - Core structure is complete with stub implementations. Ready for:
- Opening in Cursor/VS Code
- Implementing business logic
- Adding real integrations (LLM, market data, Neo4j, etc.)

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL (for canonical storage)
- Redis (optional - for job state)
- Neo4j (optional - for GraphRAG)

**Windows Users:** The Makefile uses Unix commands (`find`, `read`, etc.). Either:
- Install [Git Bash](https://git-scm.com/downloads) and run `make` commands there
- Install [WSL2](https://docs.microsoft.com/en-us/windows/wsl/install) for full Linux compatibility
- Run commands directly: `poetry run <command>` (see Makefile for mappings)

### Installation

#### 1. Clone and Navigate

```bash
cd trading-mvp
```

#### 2. Install Dependencies

Using Poetry (recommended):
```bash
make dev-install
# or
poetry install --with dev --extras all
```

Using pip:
```bash
pip install -e ".[dev,all]"
```

#### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your database URLs and API keys
```

#### 4. Initialize Database

```bash
make db-init
# or
poetry run python -c "import asyncio; from src.db.session import init_db; asyncio.run(init_db())"
```

#### 5. Run Server

```bash
make run
# or
poetry run python -m src.main
```

Visit `http://localhost:8000` for API docs at `http://localhost:8000/docs`

## 📂 Project Structure

```
trading-mvp/
├── src/
│   ├── api/              # FastAPI routers (perception, agent, execution, memory, rl, config)
│   ├── models/           # Pydantic domain models + SQLAlchemy ORM
│   ├── orchestrator/     # Episode orchestration logic
│   ├── adapters/         # Interface stubs (market data, vision, Kronos, LLM, GraphRAG, etc.)
│   ├── services/         # Business logic layer
│   ├── db/               # Database session management + Alembic migrations
│   ├── config/           # Settings + logging
│   ├── utils/            # Trace ID, error classes
│   └── main.py           # FastAPI app entry point
├── tests/                # Pytest tests
├── pyproject.toml        # Poetry dependencies
├── Makefile              # Dev commands
├── alembic.ini           # Alembic config
└── .env.example          # Environment variables template
```

## ✨ Key Features

### 📊 API Endpoints

- **Perception**: `/perception/vision/parse_chart`, `/perception/market_state/build`
- **Agent**: `/agent/propose_trades`
- **Execution**: `/execution/dryrun/execute`
- **Memory**: `/memory/store_episode`, `/memory/query_similar`
- **RL**: `/rl/evaluate_episode`, `/rl/policy_hints`
- **Config**: `/config/risk`, `/config/agent_modes`, `/config/tools`
- **Replay**: `/replay/episode`

### 🏗️ Architecture Highlights

- **Async-first**: SQLAlchemy 2.0 async, FastAPI async
- **Typed everywhere**: Pydantic v2 for validation + serialization
- **Structured logging**: JSON logs with trace_id propagation (OpenTelemetry-ready)
- **Adapter pattern**: Clean interfaces for all external dependencies
- **Episode orchestration**: Atomic workflow with retry/compensation logic
- **Stub implementations**: Deterministic dummy data for rapid development

## 🔧 Tech Stack

- **Python 3.11+**
- **FastAPI** (async HTTP framework)
- **Pydantic v2** (data validation)
- **SQLAlchemy 2.0** (async ORM)
- **Alembic** (migrations)
- **PostgreSQL** (canonical store)
- **Redis** (optional - job state)
- **Neo4j** (optional - GraphRAG)

## 🧪 Testing

Run tests:
```bash
make test
# or
poetry run pytest
```

With coverage:
```bash
make test-cov
# or
poetry run pytest --cov=src --cov-report=html
```

## 📝 Development Commands

```bash
make help              # Show all commands
make install           # Install dependencies
make dev-install       # Install with dev dependencies
make run               # Start development server
make test              # Run tests
make db-init           # Initialize database
make migrate           # Run migrations
make migrate-create    # Create new migration
make format            # Format code (black + ruff)
make lint              # Run linters
make clean             # Clean temporary files
```

## 🚧 Next Steps (Implementation TODOs)

### High Priority
1. **Database Persistence**: Implement actual DB writes in services (currently stubs)
2. **Real Market Data**: Replace `StubMarketDataProvider` with Binance/exchange integration
3. **LLM Integration**: Replace `StubAgentFlowClient` with OpenAI/Anthropic client
4. **Vision Model**: Implement real chart parsing (YOLO/OpenCV)
5. **Kronos Model**: Integrate time-series prediction model

### Medium Priority
6. **GraphRAG Memory**: Integrate Neo4j for episode graph storage
7. **Redis Job Queue**: Wire up actual background workers for async jobs
8. **Policy Hints Logic**: Implement RL reward calculation and hint generation
9. **Dry-run Simulator**: Enhance with realistic slippage/fee models
10. **Authentication**: Add user auth and multi-tenancy

### Low Priority
11. **Monitoring**: Add Prometheus metrics
12. **Caching**: Implement Redis caching layer
13. **Rate Limiting**: Add API rate limiting
14. **Documentation**: Generate API docs with examples

## 🐛 Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running: `pg_isready`
- Check DATABASE_URL in `.env`
- For local dev, use: `postgresql+asyncpg://postgres:postgres@localhost:5432/trading_mvp`

### Import Errors
- Ensure you're in the project root when running commands
- Activate virtual environment: `poetry shell`
- Reinstall if needed: `poetry install`

### Tests Failing
- Tests use in-memory SQLite, no Postgres needed
- Check pytest output for specific failures
- Run with `-v` for verbose output: `pytest -v`

## 📚 Documentation

- See [.cursor/rules/backend_arch_prompt_spec.md](/.cursor/rules/backend_arch_prompt_spec.md) for full architecture spec
- API docs available at `http://localhost:8000/docs` when server is running
- Each module has inline docstrings explaining purpose and usage

## 📄 License

MIT License

---

**Backend skeleton generated for AI Trading MVP**
