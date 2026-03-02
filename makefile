.PHONY: run lint

install:
	uv run playwright install chrome

run:
	uv run ./run.py

lint:
	pre-commit run --all-files --color=never

test:
	uv run pytest

test_cov:
	uv run pytest --cov=. --cov-report=html
