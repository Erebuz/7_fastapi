.PHONY: run lint

dev:
	uv run fastapi dev src/web.py --host 127.0.0.1 --port 8080

lint:
	pre-commit run --all-files --color=never

test:
	uv run pytest

test_cov:
	uv run pytest --cov=. --cov-report=html
