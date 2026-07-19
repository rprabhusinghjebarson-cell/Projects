.PHONY: install test lint fix format streamlit notebook clean

install:
	pip install -r requirements.txt

test:
	pytest

lint:
	ruff check .

fix:
	ruff check . --fix

format:
	black .

streamlit:
	streamlit run app/streamlit_app.py

notebook:
	jupyter lab

clean:
	python -c "from pathlib import Path; [p.unlink() for p in Path('.').rglob('*.pyc')]; print('Cleaned Python bytecode files')"
