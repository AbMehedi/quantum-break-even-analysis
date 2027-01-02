export HOST_UID := $(shell id -u)
export HOST_GID := $(shell id -g)
RUN := docker compose run --rm dev

.PHONY: build shell test data lock results notebook lab study-figures docs docs-build

build:   ## Build the image
	docker compose build dev
shell:   ## Open a shell in the container
	$(RUN) bash
test:    ## Run all tests except hardware ones
	$(RUN) pytest -q -m "not hardware"
data:    ## Download and verify the P450 dataset (about 600 MB)
	$(RUN) bash scripts/fetch_data.sh
results: ## Recompute figures and docs/results.md
	$(RUN) python scripts/run_stage1.py
notebook: results ## Execute both notebooks and save their output
	$(MAKE) -j2 run-nb-figures run-nb-advantage
run-nb-%:
	$(RUN) jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.record_timing=False notebooks/$*.ipynb
lab:     ## Open the notebooks in a browser; use the 127.0.0.1 link it prints
	docker compose run --rm -p 127.0.0.1:8888:8888 dev jupyter lab --ip 0.0.0.0 --no-browser --notebook-dir notebooks
study-figures: ## Redraw the figures in docs/study
	$(RUN) python scripts/make_study_figures.py
lock:    ## Re-resolve requirements.txt into requirements.lock
	docker run --rm --platform linux/amd64 -v "$(CURDIR)":/work -w /work -e HOME=/tmp \
	  -u $(HOST_UID):$(HOST_GID) ghcr.io/astral-sh/uv:python3.11-bookworm-slim \
	  uv pip compile requirements.txt -o requirements.lock --no-cache -q
docs:    ## Preview the documentation at http://localhost:8001
	docker compose up --build docs
docs-build: ## Build the documentation into site/
	docker compose run --rm --build docs zensical build --clean
