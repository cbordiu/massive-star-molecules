"""Fetch corpus metadata from NASA ADS and download the full texts.

Reads the bibcode list in corpus/bibcodes.txt, writes corpus/papers.json and
downloads each paper to corpus/pdf/ (arXiv version when there is one, else the
publisher PDF through the ADS link gateway, else the ADS scan). PDFs and
derived text are not committed; this script rebuilds them.

Requires an ADS API token in ~/.ads/dev_key or $ADS_DEV_KEY.
"""

import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

from progress import log

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
FIELDS = "bibcode,title,year,doi,identifier,author,pub,volume,page,citation_count"


def token() -> str:
    return os.environ.get("ADS_DEV_KEY") or (Path.home() / ".ads" / "dev_key").read_text().strip()


def fetch_metadata(bibcodes: list[str]) -> list[dict]:
    req = urllib.request.Request(
        f"https://api.adsabs.harvard.edu/v1/search/bigquery?q=*:*&fl={FIELDS}&rows=2000",
        data=("bibcode\n" + "\n".join(bibcodes)).encode(),
        headers={"Authorization": f"Bearer {token()}", "Content-Type": "big-query/csv"},
    )
    docs = json.load(urllib.request.urlopen(req))["response"]["docs"]
    out = []
    for p in docs:
        arxiv = [i.split(":", 1)[1] for i in p.get("identifier", []) if i.lower().startswith("arxiv:")]
        out.append({
            "bibcode": p["bibcode"], "title": p["title"][0], "year": int(p["year"]),
            "first_author": p["author"][0], "second_author": p["author"][1] if len(p["author"]) > 1 else None,
            "n_authors": len(p["author"]),
            "journal": p.get("pub"), "volume": p.get("volume"), "page": (p.get("page") or [None])[0],
            "doi": (p.get("doi") or [None])[0], "arxiv": arxiv[0] if arxiv else None,
            "citations": p.get("citation_count"),
        })
    return sorted(out, key=lambda x: (x["year"], x["bibcode"]))


def complete_pdf(path: Path) -> bool:
    """A whole PDF: the header, and the end-of-file marker near the end. A download cut off midway keeps
    its header, so checking the header alone lets a truncated file through (2021ApJ...914..117T, 2026-10-02)."""
    if not path.exists():
        return False
    data = path.read_bytes()
    return data.startswith(b"%PDF") and b"%%EOF" in data[-2048:]


def sources(paper: dict) -> list[str]:
    """Where to look, in order: arXiv when there is a version there, else the publisher PDF, then the ADS scan.
    The publisher link can fail outright: for 1995ApJ...448..416M the ADS gateway answers with a relative
    redirect that loops until curl gives up (exit 47, 2026-10-18), while the scan downloads fine."""
    if paper["arxiv"]:
        return [f"https://arxiv.org/pdf/{paper['arxiv']}"]
    gateway = f"https://ui.adsabs.harvard.edu/link_gateway/{paper['bibcode']}"
    return [f"{gateway}/PUB_PDF", f"{gateway}/ADS_PDF"]


def download(paper: dict) -> None:
    """Try each source until one gives a complete PDF; a failed source is logged, never raised, so one
    bad link marks that paper as having no full text instead of stopping a whole run."""
    dest = CORPUS / "pdf" / f"{paper['bibcode']}.pdf"
    if complete_pdf(dest):
        return
    if dest.exists():
        log("fetch", f"{paper['bibcode']}: incomplete PDF, downloading again")
        dest.unlink()
    for url in sources(paper):
        result = subprocess.run(["curl", "-sL", "--max-redirs", "10", "-A", "Mozilla/5.0", "-o", str(dest), url])
        if result.returncode == 0 and complete_pdf(dest):
            log("fetch", f"{paper['bibcode']}: {url}")
            time.sleep(3)  # be polite to arXiv
            return
        dest.unlink(missing_ok=True)  # publishers often return an HTML page instead; a download can be cut off
        why = f"curl exit {result.returncode}" if result.returncode else "not a complete PDF"
        log("fetch", f"{paper['bibcode']}: {why} from {url}")
    log("fetch", f"{paper['bibcode']}: NO PDF from any source (add it to corpus/pdf/ by hand)")


def read_bibcodes() -> dict[str, dict]:
    """corpus/bibcodes.txt: `bibcode  star1,star2  # note` per line."""
    entries = {}
    for line in (CORPUS / "bibcodes.txt").read_text().splitlines():
        body, _, note = line.partition("#")
        parts = body.split()
        if not parts:
            continue
        entries[parts[0]] = {"stars": parts[1].split(",") if len(parts) > 1 else [],
                             "control": "control" in note.lower()}
    return entries


def main() -> None:
    entries = read_bibcodes()
    log("fetch", f"ADS metadata for {len(entries)} bibcode(s)")
    papers = fetch_metadata(list(entries))
    for p in papers:
        p.update(entries[p["bibcode"]])
    (CORPUS / "papers.json").write_text(json.dumps(papers, indent=1, ensure_ascii=False))
    (CORPUS / "pdf").mkdir(exist_ok=True)
    for p in papers:
        download(p)


if __name__ == "__main__":
    main()
