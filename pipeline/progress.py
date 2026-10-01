"""Progress lines tagged with the pipeline step, so a long run shows where it is.

    14:02:31 [pdf2md]   2025A&A...698A.179D: converting (Docling)
    14:03:10 [extract]  2025A&A...698A.179D: call 1, 81,204 chars of Markdown
    14:03:39 [complete] 2025A&A...698A.179D: SUCCESS, 2 addition(s)

Tags: fetch, pdf2txt, pdf2md, search, screen, gate, extract, complete, verify,
promote, summary, site. Lines go to stdout, flushed, one print per line so
worker threads never interleave within a line.
"""

import time

WIDTH = 10  # "[complete]" is the longest tag


def log(step: str, msg: str) -> None:
    print(f"{time.strftime('%H:%M:%S')} {f'[{step}]':{WIDTH}} {msg}", flush=True)
