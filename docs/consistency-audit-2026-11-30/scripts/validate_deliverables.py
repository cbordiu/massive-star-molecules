#!/usr/bin/env python3
"""Validate `report/findings.jsonl` and `report/consistency-report.md` against all `report/prompt.md` rules."""

import ast
import json
import re
from collections import Counter
from pathlib import Path

from common import ROOT, load_atlas

REPORT_DIR = ROOT / "report"
SCRIPTS_DIR = REPORT_DIR / "scripts"
JSONL_PATH = REPORT_DIR / "findings.jsonl"
MD_PATH = REPORT_DIR / "consistency-report.md"

EXPECTED_KEYS = [
    "category",
    "severity",
    "layer",
    "confidence",
    "bibcode",
    "star",
    "record_id",
    "search_index",
    "field",
    "value",
    "problem",
    "evidence",
    "fix",
]

STDLIB_ALLOWLIST = {
    "ast", "collections", "csv", "datetime", "difflib", "functools", "glob",
    "hashlib", "html", "io", "itertools", "json", "math", "os", "pathlib",
    "re", "statistics", "string", "sys", "textwrap", "typing", "unicodedata",
}


def main():
    atlas = load_atlas()
    valid_rec_ids = {r["id"] for r in atlas["records"]}
    papers_by_bib = {p["bibcode"]: p for p in atlas["papers"]}

    # 1. Validate JSONL structure, keys, enums, record_ids, search_indices, and <=300-char paper quotes
    raw_lines = JSONL_PATH.read_text(encoding="utf-8").splitlines()
    assert len(raw_lines) > 0, "findings.jsonl is empty"

    findings = []
    for i, ln in enumerate(raw_lines, 1):
        obj = json.loads(ln)
        assert list(obj.keys()) == EXPECTED_KEYS, f"Line {i} wrong keys: {list(obj.keys())}"
        assert obj["category"] in set("ABCDEFGHI"), f"Line {i} bad category: {obj['category']}"
        assert obj["severity"] in {"high", "medium", "low"}, f"Line {i} bad severity: {obj['severity']}"
        assert obj["layer"] in {"extraction", "derivation", "scope"}, f"Line {i} bad layer: {obj['layer']}"
        assert obj["confidence"] in {"confirmed", "likely", "unsure"}, f"Line {i} bad confidence: {obj['confidence']}"
        assert isinstance(obj["bibcode"], str) and len(obj["bibcode"]) >= 10, f"Line {i} bad bibcode: {obj['bibcode']}"
        assert "\n" not in obj["fix"], f"Line {i} multi-line fix"

        if obj["record_id"] is not None:
            assert obj["record_id"] in valid_rec_ids, f"Line {i} unknown record_id: {obj['record_id']}"
        if obj["search_index"] is not None:
            assert isinstance(obj["search_index"], int) and obj["search_index"] >= 0, f"Line {i} bad search_index"
            p = papers_by_bib.get(obj["bibcode"])
            assert p is not None, f"Line {i} search_index on excluded paper"
            obs = p["by_star"][obj["star"]]["observations"]
            assert obj["search_index"] < len(obs), f"Line {i} search_index {obj['search_index']} >= {len(obs)}"

        # Check all Paper (... p. N): "..." quotes are <= 300 chars
        for m in re.finditer(r'Paper \([^)]+ p\. \d+\): "(.*?)"(?=$|\s*[A-Z]|\s*$)', obj["evidence"]):
            q = m.group(1)
            assert len(q) <= 300, f"Line {i} paper quote exceeds 300 chars ({len(q)}): {q[:80]}..."
        findings.append(obj)

    # 2. Check uniqueness of (category, bibcode, star, record_id, search_index, field)
    key_counts = Counter(
        (f["category"], f["bibcode"], f["star"], f["record_id"], f["search_index"], f["field"])
        for f in findings
    )
    dups = {k: v for k, v in key_counts.items() if v > 1}
    assert not dups, f"Duplicate finding keys found: {dups}"

    # 3. Verify all 6 seed issues from report/prompt.md lines 97-103 are present in findings.jsonl AND consistency-report.md
    md_text = MD_PATH.read_text(encoding="utf-8")
    seeds = [
        ("Seed 1: NNH+ vs N2H+ (2013ApJS..209...38K)", lambda f: f["category"] == "A" and f["bibcode"] == "2013ApJS..209...38K" and "NNH+" in str(f["value"])),
        ("Seed 2: [2.0, 2.0] from 2 GHz total bandwidth (2016ApJ...833...48L)", lambda f: f["category"] == "B" and f["bibcode"] == "2016ApJ...833...48L" and f["search_index"] == 0),
        ("Seed 3: [1.0, 1.0] from lower J of J=2-1, 86.243442 GHz (2018NatCo...9.2534Y)", lambda f: f["category"] == "B" and f["bibcode"] == "2018NatCo...9.2534Y" and f["search_index"] == 2),
        ("Seed 4: 2997924.58 GHz from ~0.1 um centered on Bra (2017AJ....154..186K)", lambda f: f["category"] == "B" and f["bibcode"] == "2017AJ....154..186K" and f["search_index"] == 1),
        ("Seed 5: 62.841 GHz from OCR-merged 47706825 A (2011A&A...532A.138T)", lambda f: f["category"] == "B" and f["bibcode"] == "2011A&A...532A.138T" and f["search_index"] == 0),
        ("Seed 6: APEX CO, SiO, CS left out as interstellar on MWC 137 (2017AJ....154..186K)", lambda f: f["category"] == "D" and f["bibcode"] == "2017AJ....154..186K" and f["star"] == "mwc-137"),
    ]
    for label, pred in seeds:
        matched = [f for f in findings if pred(f)]
        assert len(matched) == 1, f"Seed check failed ({label}): matched {len(matched)}"
        assert matched[0]["bibcode"] in md_text, f"Seed bibcode missing from markdown: {label}"

    # 4. Validate Markdown table row counts match JSONL finding counts exactly
    md_finding_rows = [
        ln for ln in md_text.splitlines()
        if ln.startswith("| `") and not ln.startswith("| `report/scripts/")
    ]
    assert len(md_finding_rows) == len(findings), (
        f"Markdown finding rows ({len(md_finding_rows)}) != JSONL lines ({len(findings)})"
    )

    # 5. Validate all scripts in report/scripts/*.py use ONLY Python standard library + local sibling modules,
    #    and every .py script in report/scripts/ is documented in consistency-report.md!
    local_mods = {p.stem for p in SCRIPTS_DIR.glob("*.py")} | {p.stem for p in (ROOT / "pipeline").glob("*.py")}
    for py in sorted(SCRIPTS_DIR.glob("*.py")):
        assert f"`report/scripts/{py.name}`" in md_text, f"Script {py.name} missing from consistency-report.md script table!"
        tree = ast.parse(py.read_text(encoding="utf-8"), filename=str(py))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    assert top in STDLIB_ALLOWLIST or top in local_mods, f"Non-stdlib import {top} in {py.name}"
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                assert top in STDLIB_ALLOWLIST or top in local_mods, f"Non-stdlib import {top} in {py.name}"

    print(f"ALL VALIDATION CHECKS PASSED!")
    print(f"  JSONL findings : {len(findings)}")
    print(f"  MD table rows  : {len(md_finding_rows)}")
    print(f"  Confidence     : {dict(Counter(f['confidence'] for f in findings))}")
    print(f"  Severity       : {dict(Counter(f['severity'] for f in findings))}")
    print(f"  Layer          : {dict(Counter(f['layer'] for f in findings))}")
    print(f"  Scripts checked: {len(local_mods)} stdlib-only Python scripts")


if __name__ == "__main__":
    main()
