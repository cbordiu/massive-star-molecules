# Atlas of Circumstellar Chemistry — prototype pipeline
PY ?= .venv/bin/python

venv:          ## create the local environment
	uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt

corpus:        ## fetch ADS metadata and PDFs, then convert to text
	$(PY) pipeline/fetch_corpus.py
	$(PY) pipeline/pdf_to_text.py
	$(PY) pipeline/pdf_to_md.py    # extraction input (needs requirements-md.txt)

extract:       ## run the extraction model (Claude Code, no tools) on papers without an extraction
	$(PY) pipeline/extract.py

year:          ## search, screen and full-text check one year: make year Y=2024
	$(PY) pipeline/search.py --year $(Y)
	$(PY) pipeline/screen.py --year $(Y) --workers 2
	$(PY) pipeline/screen.py --year $(Y) --workers 1   # retries failures
	$(PY) pipeline/eligibility.py --year $(Y) --workers 2
	$(PY) pipeline/eligibility.py --year $(Y) --workers 1   # retries failures
	$(PY) pipeline/year_summary.py --year $(Y)

audit:         ## deterministic quote/value checks
	$(PY) pipeline/verify.py

site: audit    ## rebuild site/data/atlas.js
	$(PY) pipeline/build_site.py

serve: site    ## serve the static site on http://localhost:8765
	cd site && $(PY) -m http.server 8765

.PHONY: corpus extract year audit site serve
