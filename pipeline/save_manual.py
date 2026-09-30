"""Save an extraction produced outside agy (e.g. by Claude for the demo).

The input is a JSON file that follows pipeline/schema.json exactly (the same
contract Gemini gets). It is validated, wrapped with provenance, written to
extractions/<bibcode>__<star>.json and immediately audited, so failing quotes
are reported straight away.

Usage:
    python pipeline/save_manual.py STAR_ID path/to/extraction.json [--model claude-opus-5-5]
"""

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "pipeline" / "schema.json"
TEXT_DIR = ROOT / "corpus" / "text"
OUT_DIR = ROOT / "extractions"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("star")
    ap.add_argument("extraction")
    ap.add_argument("--model", default="claude-opus-5-5")
    args = ap.parse_args()

    stars = {s["id"] for s in json.loads((ROOT / "pipeline" / "stars.json").read_text())}
    if args.star not in stars:
        sys.exit(f"unknown star id {args.star!r}; known: {sorted(stars)}")
    extraction = json.loads(Path(args.extraction).read_text())
    validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
    errors = list(validator.iter_errors(extraction))
    if errors:
        for e in errors[:10]:
            print(f"SCHEMA ERROR at /{'/'.join(map(str, e.path))}: {e.message[:200]}")
        sys.exit(1)
    bibcode = extraction["bibcode"]
    text = TEXT_DIR / f"{bibcode}.txt"
    if not text.exists():
        sys.exit(f"no source text for {bibcode}")

    out = OUT_DIR / f"{bibcode}__{args.star}.json"
    out.write_text(json.dumps({
        "bibcode": bibcode,
        "star": args.star,
        "ok": True,
        "provenance": {
            "extractor": f"Claude ({args.model}), demo extraction outside agy",
            "model": args.model,
            "input_mode": "full text read by the model",
            "prompt_template_sha256": sha256(ROOT / "pipeline" / "prompt.md"),
            "schema_sha256": sha256(SCHEMA),
            "source_sha256": sha256(text),
            "source_layout_sha256": sha256(TEXT_DIR / f"{bibcode}.layout.txt"),
            "finished": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "status": "SUCCESS",
        },
        "extraction": extraction,
    }, indent=1, ensure_ascii=False))

    summary = verify.audit_file(out)
    data = json.loads(out.read_text())
    print(f"saved {out.name}: {len(extraction['records'])} records, audit {summary}")
    for i, obs in enumerate(data["extraction"].get("observations", [])):
        if obs["audit"]["verdict"] not in ("exact", "exact_moved"):
            print(f"  FIX observation quote [{i} {obs['facility']}] {obs['audit']}: {obs['evidence']['quote'][:90]!r}")
    n_obs = len(data["extraction"].get("observations", []))
    for rec in data["extraction"]["records"]:
        if any(not 0 <= j < n_obs for j in rec.get("observations", [])):
            print(f"  FIX observation index [{rec['species']}] {rec['observations']} (paper lists {n_obs})")
    for rec in data["extraction"]["records"]:
        a = rec["audit"]
        if a["quote"]["verdict"] not in ("exact", "exact_moved"):
            print(f"  FIX record quote  [{rec['species']}] {a['quote']}: {rec['evidence']['quote'][:90]!r}")
        for q, v in zip(rec["quantities"], a["values"]):
            if v["quote"]["verdict"] not in ("exact", "exact_moved"):
                print(f"  FIX value quote   [{rec['species']} {q['kind']}={q['value']}] {v['quote']}")
            elif "quote_max" in v and v["quote_max"]["verdict"] not in ("exact", "exact_moved"):
                print(f"  FIX max quote     [{rec['species']} {q['kind']}={q['value']}] {v['quote_max']}")
            elif not v["in_quote"]:
                print(f"  FIX number absent [{rec['species']} {q['kind']}={q['value']}] tokens {v['tokens']} not in quote")


if __name__ == "__main__":
    main()
