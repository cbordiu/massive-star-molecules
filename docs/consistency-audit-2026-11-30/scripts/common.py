"""Shared data loaders (standard library only) for CSE Atlas consistency audit scripts."""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[3]  # docs/consistency-audit-2026-11-30/scripts -> repository root


def load_atlas() -> dict:
    text = (ROOT / "site" / "data" / "atlas.js").read_text(encoding="utf-8")
    prefix = "window.ATLAS = "
    assert text.startswith(prefix), "Unexpected atlas.js header"
    payload = text[len(prefix):].rstrip()
    if payload.endswith(";"):
        payload = payload[:-1]
    return json.loads(payload)


def load_extractions() -> dict[str, dict]:
    out = {}
    for p in sorted((ROOT / "extractions").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        out[p.stem] = d
    return out


def load_stars_json() -> list[dict]:
    return json.loads((ROOT / "pipeline" / "stars.json").read_text(encoding="utf-8"))


def load_overrides() -> dict:
    return json.loads((ROOT / "pipeline" / "star_overrides.json").read_text(encoding="utf-8"))


def load_papers_json() -> list[dict]:
    return json.loads((ROOT / "corpus" / "papers.json").read_text(encoding="utf-8"))


def load_text_sources() -> dict:
    p = ROOT / "corpus" / "text_sources.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
