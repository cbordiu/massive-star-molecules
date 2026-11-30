#!/usr/bin/env python3
"""Helper utilities for finding construction, star labels, and <=300-char verbatim paper quotes."""

import re
from common import ROOT

TEXT_DIR = ROOT / "corpus" / "text"
_PAGE_CACHE: dict[str, dict[int, str]] = {}


def get_pages(bib: str) -> dict[int, str]:
    if bib in _PAGE_CACHE:
        return _PAGE_CACHE[bib]
    res: dict[int, str] = {}
    for ext in (".md", ".layout.txt", ".txt"):
        p = TEXT_DIR / f"{bib}{ext}"
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="replace")
            parts = re.split(r"\n?=== PAGE (\d+) ===\n?", txt)
            res = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
            break
    _PAGE_CACHE[bib] = res
    return res


def clean_ws(s: str) -> str:
    s = "".join(ch if ch >= " " or ch in "\t" else " " for ch in s)
    return re.sub(r"\s+", " ", s).strip()


def find_paper_quote(bib: str, regex: str, max_len: int = 240) -> tuple[int | None, str | None]:
    """Return (page, verbatim_snippet <= max_len chars) from corpus/text/<bib>.md, or (None, None)."""
    assert max_len <= 300
    pages = get_pages(bib)
    if not pages:
        return None, None
    rx = re.compile(regex, re.I)
    for pno, ptxt in sorted(pages.items()):
        for raw_line in ptxt.splitlines():
            m = rx.search(raw_line)
            if m:
                line = clean_ws(raw_line)
                m2 = rx.search(line)
                if len(line) <= max_len:
                    return pno, line
                if m2:
                    start = max(0, m2.start() - (max_len - (m2.end() - m2.start())) // 2)
                    end = min(len(line), start + max_len)
                    start = max(0, end - max_len)
                    return pno, line[start:end].strip()
                return pno, line[:max_len].strip()
        # Fallback: search across collapsed page whitespace if split across line break
        flat = clean_ws(ptxt)
        m = rx.search(flat)
        if m:
            span = m.end() - m.start()
            if span > max_len:
                return pno, flat[m.start():m.start() + max_len].strip()
            pad = (max_len - span) // 2
            start = max(0, m.start() - pad)
            end = min(len(flat), start + max_len)
            start = max(0, end - max_len)
            return pno, flat[start:end].strip()
    return None, None


def fmt_quote(bib: str, regex: str, max_len: int = 220) -> tuple[bool, str]:
    """Return (found, formatted_quote_string) with quote strictly <= 300 chars."""
    pno, q = find_paper_quote(bib, regex, max_len=max_len)
    if pno is not None and q:
        assert len(q) <= 300
        return True, f'Paper ({bib} p. {pno}): "{q}"'
    return False, ""


def rec_verified_quote(rec: dict, max_len: int = 220) -> tuple[bool, str]:
    """Extract verified <=300-char quote + page from a record's evidence if verified in corpus/text."""
    ev = rec.get("evidence") or {}
    q = clean_ws(ev.get("quote") or "")
    pg = ev.get("page")
    verdict = ((rec.get("audit") or {}).get("quote") or {}).get("verdict")
    bib = rec.get("bibcode", "")
    if q and pg and verdict in ("exact", "normalized"):
        if len(q) > max_len:
            q = q[:max_len].strip()
        return True, f'Paper ({bib} p. {pg}): "{q}"'
    if q and bib:
        # Try locating a clean substring in corpus/text
        sub = re.escape(q[:40]) if len(q) >= 12 else re.escape(q)
        ok, s = fmt_quote(bib, sub, max_len=max_len)
        if ok:
            return True, s
    return False, ""


def obs_verified_quote(bib: str, obs: dict, max_len: int = 220) -> tuple[bool, str]:
    """Extract verified <=300-char quote + page from an observation's evidence if verified in corpus/text."""
    ev = obs.get("evidence") or {}
    q = clean_ws(ev.get("quote") or "")
    pg = ev.get("page")
    verdict = (obs.get("audit") or {}).get("verdict")
    if q and pg and verdict in ("exact", "normalized"):
        if len(q) > max_len:
            q = q[:max_len].strip()
        return True, f'Paper ({bib} p. {pg}): "{q}"'
    if q and bib:
        sub = re.escape(q[:40]) if len(q) >= 12 else re.escape(q)
        ok, s = fmt_quote(bib, sub, max_len=max_len)
        if ok:
            return True, s
    return False, ""


def make_finding(
    *,
    category: str,
    subcat: str,
    severity: str,
    layer: str,
    confidence: str,
    bibcode: str,
    star: str | None,
    record_id: str | None,
    search_index: int | None,
    field: str,
    value,
    problem: str,
    evidence: str,
    fix: str,
    confirmed_in_paper: bool = False,
) -> dict:
    assert category in ("A", "B", "C", "D", "E", "F", "G", "H", "I"), category
    assert severity in ("high", "medium", "low"), severity
    assert layer in ("extraction", "derivation", "scope"), layer
    assert confidence in ("confirmed", "likely", "unsure"), confidence
    assert "\n" not in fix.strip(), f"Fix must be one line: {fix}"
    return {
        "category": category,
        "severity": severity,
        "layer": layer,
        "confidence": confidence,
        "bibcode": bibcode,
        "star": star,
        "record_id": record_id,
        "search_index": search_index,
        "field": field,
        "value": value,
        "problem": clean_ws(problem),
        "evidence": clean_ws(evidence),
        "fix": clean_ws(fix),
        "_subcat": subcat,
        "_confirmed_in_paper": bool(confirmed_in_paper),
    }
