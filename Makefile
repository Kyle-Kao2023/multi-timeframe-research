.PHONY: help install dev-install test run migrate db-init clean format lint

help:
	@echo "AI Trading MVP - Development Commands"
	@echo ""
	@echo "  make install       Install dependencies"
	@echo "  make dev-install   Install with dev dependencies"
	@echo "  make run           Start development server"
	@echo "  make test          Run tests"
	@echo "  make db-init       Initialize database"
	@echo "  make migrate       Run database migrations"
	@echo "  make format        Format code with black"
	@echo "  make lint          Run linters"
	@echo "  make clean         Clean temporary files"

install:
	poetry install

dev-install:
	poetry install --with dev --extras all

run:
	poetry run python -m src.main

test:
	poetry run pytest

test-cov:
	poetry run pytest --cov=src --cov-report=html

db-init:
	poetry run python -c "import asyncio; from src.db.session import init_db; asyncio.run(init_db())"

migrate:
	poetry run alembic upgrade head

migrate-create:
	@read -p "Enter migration message: " msg; \
	poetry run alembic revision --autogenerate -m "$$msg"

format:
	poetry run black src tests
	poetry run ruff check --fix src tests

lint:
	poetry run black --check src tests
	poetry run ruff check src tests
	poetry run mypy src

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -rf htmlcov .coverage 2>/dev/null || true
