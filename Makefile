ifeq ($(OS),Windows_NT)
    VENV_BIN = .venv/Scripts
    PYTHON = python
else
    VENV_BIN = .venv/bin
    PYTHON = python3
endif

install:
	$(PYTHON) -m venv .venv
	$(VENV_BIN)/pip install -r requirements.txt

run:
	$(VENV_BIN)/python -m uvicorn main:app --reload
lint:
	$(VENV_BIN)/ruff check .

format:
	$(VENV_BIN)/ruff format .