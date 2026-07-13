# Raccourcis de développement : make install / run / test / lint / format / check

.PHONY: install run test lint format format-check check

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload

test:
	pytest --cov=app --cov-report=term-missing

lint:
	ruff check .

format:
	ruff format .

format-check:
	ruff format --check .

# Tout vérifier sans rien modifier (adapté à une CI).
check: lint format-check test
