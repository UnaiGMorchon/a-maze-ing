PYTHON = python3
VENV = venv
PIP = $(VENV)/bin/pip
RUN = $(VENV)/bin/python
MAIN = a_maze_ing
CONFIG = config.txt


.PHONY: install run debug clean lint lint-strict

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install -r requirements.txt

run:
	@$(RUN) -m $(MAIN) $(CONFIG)

debug:
	@$(RUN) -m pdb -m $(MAIN) $(CONFIG)

lint:
	$(VENV)/bin/flake8 . --extend-exclude=$(VENV)
	$(VENV)/bin/mypy . --exclude '$(VENV)/' --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(VENV)/bin/flake8 . --extend-exclude=$(VENV)
	$(VENV)/bin/mypy . --exclude '$(VENV)/' --strict

clean:
	find . \( -path ./$(VENV) -o -path './.git' \) -prune -o -type d -name '__pycache__' -prune -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache
	find . \( -path ./$(VENV) -o -path './.git' \) -prune -o -type f -name '*.pyc' -exec rm -f {} +
