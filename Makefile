VENV_BIN := .venv/bin

.DEFAULT_GOAL := help
.PHONY: help sync sync-web format format-check lint typecheck deps test check-web test-web build-web \
	check-web-assets build docs docs-serve check clean

help:  ## Show developer commands
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

sync:  ## Synchronize the development environment
	uv sync --group dev --group workflow --group docs
	$(MAKE) sync-web

sync-web:  ## Install the locked viewer dependencies
	npm --prefix viewer ci

format:  ## Format and autofix source and tests
	$(VENV_BIN)/ruff format src tests
	$(VENV_BIN)/ruff check --fix src tests

format-check:  ## Check formatting without changing files
	$(VENV_BIN)/ruff format --check src tests

lint:  ## Run Ruff lint checks
	$(VENV_BIN)/ruff check src tests

typecheck:  ## Run standard Pyright in strict mode
	$(VENV_BIN)/pyright

deps:  ## Validate dependency declarations
	$(VENV_BIN)/deptry .

test:  ## Run tests with branch coverage
	$(VENV_BIN)/pytest --cov --cov-branch

check-web:  ## Type-check the viewer in strict mode
	npm --prefix viewer run check

test-web: check-web  ## Run the viewer tests
	npm --prefix viewer test

build-web:  ## Build the viewer and copy it into the Python package
	npm --prefix viewer run sync

check-web-assets:  ## Verify the packaged viewer matches its sources
	npm --prefix viewer run check:assets

build:  ## Build and validate source and wheel distributions
	uv build
	$(VENV_BIN)/twine check dist/*

docs:  ## Build the guides and publish viewer, export and guides into build/site/
	$(VENV_BIN)/qpda site
	cd docs && ../$(VENV_BIN)/zensical build --clean
	$(VENV_BIN)/python -c "import shutil; shutil.rmtree('build/site', ignore_errors=True)"
	$(VENV_BIN)/qpda publish build/site

docs-serve:  ## Serve the published site locally
	$(VENV_BIN)/qpda view

check:  ## Run every merge-blocking quality gate
	$(MAKE) format-check lint typecheck deps test build test-web check-web-assets

clean:  ## Remove generated build and quality artifacts
	$(VENV_BIN)/python -c "import shutil, sys; [shutil.rmtree(path, ignore_errors=True) for path in sys.argv[1:]]" \
		build dist .pytest_cache .ruff_cache docs/site-src docs/site docs/.cache
