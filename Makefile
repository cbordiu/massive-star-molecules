# Atlas of Circumstellar Chemistry — prototype pipeline
PY ?= .venv/bin/python

venv:          ## create the local environment
	uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt

corpus:        ## fetch ADS metadata and PDFs, then convert to text
	$(PY) pipeline/fetch_corpus.py
	$(PY) pipeline/pdf_to_text.py

extract:       ## run Gemini (agy) on papers without an extraction
	$(PY) pipeline/extract.py

audit:         ## deterministic quote/value checks
	$(PY) pipeline/verify.py

site: audit    ## rebuild site/data/atlas.js
	$(PY) pipeline/build_site.py

serve: site    ## serve the static site on http://localhost:8765
	cd site && $(PY) -m http.server 8765

.PHONY: corpus extract audit site serve
