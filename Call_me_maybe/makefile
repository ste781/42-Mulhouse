.PHONY: install run debug clean lint lint-strict test
include .42.env

install:
	uv sync

run:
	uv run python -m src

debug:
	uv run python -m pdb -m src

clean:
	rm -rf __pycache__ .mypy_cache .pytest_cache dist build *.egg-info .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf data/output/

lint:
	uv run flake8 . --exclude=.venv,llm_sdk
	uv run mypy . --exclude .venv --exclude llm_sdk --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run flake8 . --exclude=.venv,llm_sdk
	uv run mypy . --exclude .venv --exclude llm_sdk --strict

test:
	uv run pytest
