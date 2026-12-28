.PHONY: lint test check

lint:
	python -m ruff check src tests
	python -m ruff format --check src tests

test:
	python -m pytest -q

check: lint test
