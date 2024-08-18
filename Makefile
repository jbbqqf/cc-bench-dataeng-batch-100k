.PHONY: help install lint test fmt sql-check beam-build clean

PY ?= python3
VENV ?= .venv

help:
	@echo "targets: install lint test fmt sql-check beam-build clean"

install:
	$(PY) -m venv $(VENV)
	$(VENV)/bin/pip install -U pip
	$(VENV)/bin/pip install -e ".[dev]"

lint:
	$(VENV)/bin/ruff check src tests
	$(VENV)/bin/mypy src/orbit || true   # mypy is advisory for now, too many spark stubs missing

test:
	$(VENV)/bin/pytest

fmt:
	$(VENV)/bin/ruff format src tests

sql-check:
	./scripts/sqlfmt_check.sh

beam-build:
	cd beam && mvn -q -DskipTests package

clean:
	rm -rf build dist *.egg-info .pytest_cache .mypy_cache .ruff_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
