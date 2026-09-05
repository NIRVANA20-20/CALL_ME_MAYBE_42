PROJECT_NAME := llm_sdk

GOINFRE := $(HOME)/goinfre
UV_CACHE_DIR := $(GOINFRE)/.cache/uv
VENV_DIR := $(GOINFRE)/venvs/$(PROJECT_NAME)

export UV_CACHE_DIR
export UV_LINK_MODE := copy

.PHONY: setup install run clean

setup:
	@echo "==> Creating Goinfre directories..."
	@mkdir -p $(UV_CACHE_DIR)
	@mkdir -p $(GOINFRE)/venvs

	@echo "==> Creating virtual environment..."
	@if [ ! -d "$(VENV_DIR)" ]; then \
		uv venv $(VENV_DIR); \
	else \
		echo "Virtual environment already exists."; \
	fi

	@echo "==> Linking .venv..."
	@if [ -L ".venv" ] || [ -e ".venv" ]; then \
		rm -rf .venv; \
	fi
	@ln -s $(VENV_DIR) .venv

	@echo "==> Setup complete!"
	@echo "UV cache: $(UV_CACHE_DIR)"
	@echo "Venv:     $(VENV_DIR)"

install: setup
	@echo "==> Installing dependencies..."
	@uv sync

run: install
	@echo "==> Running $(PROJECT_NAME)..."
	@uv run $(PROJECT_NAME)

clean:
	@echo "==> Removing Goinfre virtual environment..."
	@rm -rf $(VENV_DIR)
	@rm -f .venv
