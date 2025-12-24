PYTHON ?= python
MANAGE := $(PYTHON) manage.py

.PHONY: help build test coverage run migrate makemigrations shell superuser collectstatic lint fmt clean

help:
	@echo "Available commands:"
	@echo "  make build          - Build project environment (install dependencies)"
	@echo "  make test           - Run test suite with pytest"
	@echo "  make coverage       - Run tests and generate coverage reports (XML + HTML)"
	@echo "  make run            - Run Django development server"
	@echo "  make migrate        - Apply database migrations"
	@echo "  make makemigrations - Create new database migrations"
	@echo "  make shell          - Open Django shell"
	@echo "  make superuser      - Create Django superuser"
	@echo "  make collectstatic  - Collect static files"
	@echo "  make lint           - Run basic linting (flake8, if installed)"
	@echo "  make fmt            - Format code with black (if installed)"
	@echo "  make clean          - Remove Python cache and build artifacts"

# Basic "build" step for a non-containerized dev setup:
# installs dependencies from requirements.txt into the current environment.
build:
	pip install -r requirements.txt

test:
	pytest

coverage:
	pytest --cov=. --cov-report=term-missing --cov-report=xml --cov-report=html

run:
	$(MANAGE) runserver 0.0.0.0:8000

migrate:
	$(MANAGE) migrate

makemigrations:
	$(MANAGE) makemigrations

shell:
	$(MANAGE) shell

superuser:
	$(MANAGE) createsuperuser

collectstatic:
	$(MANAGE) collectstatic --noinput

lint:
	@if command -v flake8 >/dev/null 2>&1; then \
		flake8 . ; \
	else \
		echo "flake8 is not installed. Install it with 'pip install flake8'."; \
	fi

fmt:
	@if command -v black >/dev/null 2>&1; then \
		black . ; \
	else \
		echo "black is not installed. Install it with 'pip install black'."; \
	fi

clean:
	find . -name "__pycache__" -type d -exec rm -rf {} +;
	find . -name "*.py[cod]" -delete;
	rm -rf .pytest_cache .coverage htmlcov


