format:
	black src/ tests/
	ruff check --select I --fix src/ tests/
lint:
	ruff check src/ tests/
	mypy src/
test:
	pytest -v --cov=src --cov-report=term-missing
