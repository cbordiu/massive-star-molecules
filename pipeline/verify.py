"""Deterministic audit of extracted records against the source text.

For every record it checks:
  * quote  — does the detection quote occur in the paper text, and on the claimed page?
  * values — does each quantity's own quote occur in the text, and does it contain the number?
             (for a range across components: the minimum in `evidence`, the maximum in `evidence_max`)
  * observations — does the quote describing each search occur in the text?
  * eligibility  — does the quote supporting the include/exclude decision occur in the text?
  * stellar parameters — cited, not quoted: does each number appear somewhere in the paper?

Quotes may come from any rendering of the paper (reading order, layout, and
Markdown when pdf_to_md.py has made one); all are searched page by page.

Nothing here uses a model. The outcome is stored per record as `audit` and is
shown on the website next to each value.

Quote verdicts:
  exact         verbatim (after whitespace/Unicode normalization) on the claimed page
  exact_moved   verbatim, but on a different page (page corrected)
  fuzzy         >= 90% of the quote matches a contiguous span on some page
  not_found     the quote could not be located: treat the record as unverified
"""

import difflib
import json
import re
import unicodedata
from pathlib import Path

from progress import log

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "corpus" / "text"
EXTRACTIONS = ROOT / "extractions"

_TRANSLATE = str.maketrans({
    "−": "-", "–": "-", "—": "-", "‐": "-", "→": "->", "×": "x", "·": ".",
    "“": '"', "”": '"', "‘": "'", "’": "'", "ﬁ": "fi", "ﬂ": "fl", " ": " ",
})


def normalize(s: str) -> str:
    s = s.replace("\\n", "\n")  # model sometimes writes line breaks as a literal backslash-n
    # publisher PDFs sometimes encode glyphs (minus, tilde) as control characters that
    # carry no text; models drop them when quoting, so drop them on both sides
    s = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", s)
    # de-hyphenate words broken across lines ("molec-\nular"); only ASCII hyphens
    # between lowercase letters, so table dashes and minus signs are left alone
    s = re.sub(r"(?<=[a-z])-[ \t]*\n\s*(?=[a-z])", "", s)
    s = unicodedata.normalize("NFKC", s).translate(_TRANSLATE)
    return re.sub(r"\s+", " ", s).strip().lower()


def load_pages(bibcode: str) -> dict[int, list[str]]:
    pages: dict[int, list[str]] = {}
    for suffix in (".txt", ".layout.txt", ".md"):
        path = TEXT_DIR / f"{bibcode}{suffix}"
        if not path.exists():  # the Markdown rendering (pdf_to_md.py) is optional
            continue
        text = path.read_text()
        parts = re.split(r"\n=== PAGE (\d+) ===\n", text)
        for i in range(1, len(parts) - 1, 2):
            pages.setdefault(int(parts[i]), []).append(normalize(parts[i + 1]))
    return pages


def fuzzy_ratio(needle: str, hay: str) -> float:
    """Longest-block coverage of `needle` inside `hay` (0–1)."""
    if not needle:
        return 0.0
    sm = difflib.SequenceMatcher(None, needle, hay, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(needle)


def check_quote(quote: str, page: int, pages: dict[int, list[str]]) -> dict:
    q = normalize(quote)
    if len(q) < 8:
        return {"verdict": "not_found", "page": page, "note": "quote too short"}
    if any(q in t for t in pages.get(page, [])):
        return {"verdict": "exact", "page": page}
    for p, texts in pages.items():
        if any(q in t for t in texts):
            return {"verdict": "exact_moved", "page": p, "claimed_page": page}
    # fuzzy: search the claimed page and its neighbours first, then everything
    order = [page, page - 1, page + 1] + [p for p in pages if p not in (page, page - 1, page + 1)]
    best = (0.0, page)
    for p in order:
        for text in pages.get(p, []):
            # compare against a window around the quote's opening words to keep this fast
            idx = text.find(q[:12])
            window = text[max(0, idx - 50): idx + len(q) + 200] if idx >= 0 else text
            r = fuzzy_ratio(q, window) if len(window) < 20000 else 0.0
            if r > best[0]:
                best = (r, p)
        if best[0] >= 0.97:
            break
    verdict = "fuzzy" if best[0] >= 0.9 else "not_found"
    out = {"verdict": verdict, "page": best[1], "similarity": round(best[0], 3)}
    if best[1] != page:
        out["claimed_page"] = page
    return out


def value_tokens(value: str) -> list[str]:
    """Numbers that must be visible in the quote for a value like '0.7e14 - 3.5e14'.

    '3.4e14' needs '3.4'; a bare power of ten such as '1e18' needs '1018', which
    is how pdftotext renders the superscript in '10^18'.
    """
    tokens = []
    # log notation '10^15.7' is printed as a superscript and extracted as '1015.7'
    value = re.sub(r"10\s*\^\s*([+-]?\d+(?:\.\d+)?)", lambda m: "10" + m.group(1).lstrip("+"), value or "")
    if re.fullmatch(r"10[+-]?\d+(?:\.\d+)?", value.strip()):
        return [value.strip()]
    for mant, exp in re.findall(r"(\d+(?:\.\d+)?)(?:\s*[eE]\s*([+-]?\d+))?", value or ""):
        if exp and mant in ("1", "1.0"):
            tokens.append("10" + exp.lstrip("+"))
        else:
            tokens.append(mant)
    return tokens


def in_text(token: str, text: str) -> bool:
    if re.search(rf"(?<![\d.]){re.escape(token)}", text):
        return True
    # a power of ten as the Markdown text prints a superscript, with a space: '10 13 cm', '10 -6'
    power = re.fullmatch(r"10([+-]?)(\d+(?:\.\d+)?)", token)
    return bool(power) and re.search(
        rf"(?<![\d.])10 ?\^? ?{re.escape(power.group(1))} ?{re.escape(power.group(2))}(?![\d.])", text) is not None


def check_values(record: dict, pages: dict[int, list[str]]) -> list[dict]:
    """A range built across components carries `evidence_max`: its minimum must
    then be in `evidence` and its maximum in `evidence_max`."""
    out = []
    for qty in record["quantities"]:
        ev = qty.get("evidence") or record["evidence"]
        q = normalize(ev["quote"])
        tokens = value_tokens(qty["value"])
        ev_max = qty.get("evidence_max")
        if ev_max and len(tokens) >= 2:
            q_max = normalize(ev_max["quote"])
            in_quote = in_text(tokens[0], q) and in_text(tokens[-1], q_max)
        else:
            in_quote = bool(tokens) and all(in_text(t, q) for t in tokens)
        check = {"value": qty["value"], "tokens": tokens,
                 "quote": check_quote(ev["quote"], ev["page"], pages), "in_quote": in_quote}
        if ev_max:
            check["quote_max"] = check_quote(ev_max["quote"], ev_max["page"], pages)
        out.append(check)
    return out


def audit_file(path: Path) -> dict:
    data = json.loads(path.read_text())
    ext = data.get("extraction") or {}
    pages = load_pages(data["bibcode"])
    counts: dict[str, int] = {}
    for rec in ext.get("records", []):
        qa = check_quote(rec["evidence"]["quote"], rec["evidence"]["page"], pages)
        rec["audit"] = {"quote": qa, "values": check_values(rec, pages)}
        counts[qa["verdict"]] = counts.get(qa["verdict"], 0) + 1
    # the searches behind the records (contract of 2026-09-30 onwards)
    for obs in ext.get("observations", []):
        obs["audit"] = check_quote(obs["evidence"]["quote"], obs["evidence"]["page"], pages)
    # per-paper contract (protocol v3): the eligibility decision is quoted like a record
    if "eligibility" in ext:
        ev = ext["eligibility"]["evidence"]
        ext["eligibility"]["audit"] = check_quote(ev["quote"], ev["page"], pages)
    # stellar parameters are cited, not quoted: check only that each number appears in the paper
    # papers write thousands with separators ("6 400 K", "50,000 au"); compare without them
    ungroup = lambda t: re.sub(r"(?<=\d)[ ,\u2009\u202f](?=\d{3}(?!\d))", "", t)
    whole = ungroup("\n".join(t for texts in pages.values() for t in texts))
    for sp in ext.get("stellar_parameters", []):
        tokens = [] if sp["param"] in ("spectral_type", "binarity") else value_tokens(ungroup(sp["value"]))
        sp["audit"] = {"tokens": tokens, "in_paper": all(in_text(t, whole) for t in tokens)}
    data["audit_summary"] = counts
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return counts


def main() -> None:
    for path in sorted(EXTRACTIONS.glob("*.json")):
        log("verify", f"{path.stem}: {audit_file(path)}")


if __name__ == "__main__":
    main()
