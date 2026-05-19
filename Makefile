ifeq ($(OS),Windows_NT)
    VENV_BIN = .venv/Scripts
else
    VENV_BIN = .venv/bin
endif

run:
	$(VENV_BIN)/uvicorn main:app --reload

lint:
	$(VENV_BIN)/ruff check

format:
	$(VENV_BIN)/ruff format