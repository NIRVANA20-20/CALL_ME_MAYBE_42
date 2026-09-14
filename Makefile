.PHONY: install run debug clean lint lint-strict

UV := uv
PYTHON := $(UV) run python
SRC := src
ARGS := --functions_definition data/input/functions_definition.json --input data/input/function_calling_tests.json --output data/output/function_calls.json

install:
	$(UV) sync --all-packages

run:
	$(PYTHON) -m $(SRC) $(ARGS)


clean:
	rm -rf __pycache__ .mypy_cache
	rm -rf .venv *.egg-info
	find . -type d -name '__pycache__' -exec rm -rf {} +
	find . -type d -name '.mypy_cache' -exec rm -rf {} +

lint:
	$(UV) run flake8 $(SRC)
	$(UV) run mypy $(SRC) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(UV) run mypy $(SRC) --strict
	$(UV) run flake8 $(SRC)
