.PHONY: test lint compile bench clean

test:
	python3 -m unittest discover -s tests -v

compile:
	python3 -m compileall -q src tests scripts

lint:
	ruff check src tests scripts

bench:
	python3 scripts/run_benchmark.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache .ruff_cache build dist
