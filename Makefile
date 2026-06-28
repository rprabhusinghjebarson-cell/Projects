.PHONY: setup install kernel test lint format notebook api demo clean

setup:
	python scripts/setup_environment.py

install:
	pip install -r requirements.txt

kernel:
	python -m ipykernel install --user --name iitm-agentic-ai --display-name "Python (IITM Agentic AI)"

test:
	pytest

lint:
	ruff check .

format:
	black .

notebook:
	jupyter lab

api:
	uvicorn src.api.main:app --reload

demo:
	python scripts/run_demo.py

clean:
	python scripts/clean_outputs.py
