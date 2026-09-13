.PHONY: install run debug clean lint lint-strict

PYTHON := python
SRC := src

install:
	uv sync

run:
	uv run -m $(SRC)

debug:
	uv run $(PYTHON) -m pdb src/__main__.py

clean:
	rm -rf __pycache__ .mypy_cache
	rm -rf .venv *.egg-info
	find . -type d -name '__pycache__' -exec rm -rf {} +
	find . -type d -name '.mypy_cache' -exec rm -rf {} +

lint:
	uv run flake8 $(SRC)
	uv run mypy $(SRC) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run mypy $(SRC) --strict
	uv run flake8 $(SRC)
