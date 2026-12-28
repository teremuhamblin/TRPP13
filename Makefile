.PHONY: install test lint audit
install:
	python -m pip install -r requirements.txt
test:
	pytest
lint:
	ruff check src tests
audit:
	pip-audit
