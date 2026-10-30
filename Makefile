# Atlas of Circumstellar Chemistry — prototype pipeline
PY ?= .venv/bin/python

venv:          ## create the local environment (exact versions: requirements.lock)
	uv venv .venv --python 3.13 && uv pip install --python .venv/bin/python -r requirements.txt

venv-md:       ## add Docling for the Markdown rendering (CPU PyTorch, ~1.5 GB)
	uv pip install --python .venv/bin/python --extra-index-url https://download.pytorch.org/whl/cpu \
	  --index-strategy unsafe-best-match -r requirements-md.txt

venv-paper:    ## add matplotlib for the paper figures
	uv pip install --python .venv/bin/python -r requirements-paper.txt

corpus:        ## fetch ADS metadata and PDFs, then convert to text
	$(PY) pipeline/fetch_corpus.py
	$(PY) pipeline/pdf_to_text.py
	$(PY) pipeline/pdf_to_md.py    # extraction input (needs requirements-md.txt)

year:          ## search and screen one year (both screeners), then stop for the human check: make year Y=2024
	$(PY) pipeline/search.py --year $(Y)
	$(PY) pipeline/screen.py --year $(Y) --screener A --workers 2
	$(PY) pipeline/screen.py --year $(Y) --screener A --workers 1   # retries failures
	$(PY) pipeline/screen.py --year $(Y) --screener B --workers 2   # independent second screener (protocol v4)
	$(PY) pipeline/screen.py --year $(Y) --screener B --workers 1
	$(PY) pipeline/year_summary.py --year $(Y)       # writes human_check.md

extract-year:  ## after the human check passes: full-text extraction of one year, then stars: make extract-year Y=2024
	$(PY) pipeline/extract.py --year $(Y)
	$(PY) pipeline/verify.py
	$(PY) pipeline/promote.py
	$(PY) pipeline/year_summary.py --year $(Y)

audit:         ## deterministic quote/value checks
	$(PY) pipeline/verify.py

site: audit    ## rebuild site/data/atlas.js
	$(PY) pipeline/build_site.py

serve: site    ## serve the static site on http://localhost:8765
	$(PY) -m http.server 8765 --directory site

figures:       ## paper figures from site/data/atlas.js into paper/figures/ (needs make venv-paper)
	$(PY) paper/figures.py

test:          ## offline tests of the pipeline (no network, no model calls) and a syntax check of the site
	$(PY) -m unittest discover -s tests -t tests
	node --check site/app.js
	node --check site/chemistry.js

.PHONY: venv-paper corpus year extract-year audit site serve figures test
