"""Validate, audit and save stellar parameters for one star.

Input follows pipeline/star_params_schema.json. Every parameter must carry a
verbatim quote from a corpus paper; the same deterministic checks as for the
chemistry are applied (quote on page, value visible in quote). Output goes to
star_params/<star>.json.

Usage:
    python pipeline/save_params.py path/to/params.json [--model claude-opus-5-5]
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "pipeline" / "star_params_schema.json"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("params")
    ap.add_argument("--model", default="claude-opus-5-5")
    args = ap.parse_args()
    data = json.loads(Path(args.params).read_text())
    errors = list(jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text())).iter_errors(data))
    if errors:
        for e in errors[:10]:
            print(f"SCHEMA ERROR at /{'/'.join(map(str, e.path))}: {e.message[:200]}")
        sys.exit(1)
    problems = 0
    for p in data["parameters"]:
        text = ROOT / "corpus" / "text" / f"{p['bibcode']}.txt"
        if not text.exists():
            print(f"  FIX no source text for {p['bibcode']} ({p['param']})")
            problems += 1
            continue
        pages = verify.load_pages(p["bibcode"])
        qa = verify.check_quote(p["evidence"]["quote"], p["evidence"]["page"], pages)
        q = verify.normalize(p["evidence"]["quote"])
        tokens = verify.value_tokens(p["value"]) if p["param"] not in ("spectral_type", "binarity") else []
        in_quote = all(verify.in_text(t, q) for t in tokens)
        if p["param"] == "spectral_type":
            in_quote = verify.normalize(p["value"]).replace(" ", "") in q.replace(" ", "")
        p["audit"] = {"quote": qa, "tokens": tokens, "in_quote": in_quote}
        if qa["verdict"] not in ("exact", "exact_moved"):
            print(f"  FIX quote {p['param']}={p['value']} ({p['bibcode']}): {qa}")
            problems += 1
        elif not in_quote:
            print(f"  FIX value {p['param']}={p['value']} not visible in its quote ({p['bibcode']})")
            problems += 1
    data["provenance"] = {"extractor": f"Claude ({args.model})", "model": args.model,
                          "finished": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    out = ROOT / "star_params" / f"{data['star']}.json"
    out.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"saved {out.name}: {len(data['parameters'])} parameters, {problems} to fix")


if __name__ == "__main__":
    main()
