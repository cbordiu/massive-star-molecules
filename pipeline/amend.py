"""Amend one quote in an extraction during integration, keeping the original.

The model's quote is preserved as `original_quote`, and every amendment is
appended to extractions/integration_log.jsonl with the reason, so the atlas
always shows what the extractor said and what the integrator changed.

Usage:
    python pipeline/amend.py FILE RECORD_INDEX [QUANTITY_INDEX] [--max] --quote "..." --reason "..." [--by NAME]
Indices are 0-based; omit QUANTITY_INDEX to amend the record's own evidence.
--max amends the quantity's `evidence_max` (the maximum of a range) instead of its `evidence`.
"""

import argparse
import datetime as dt
import json
from pathlib import Path

LOG = Path(__file__).resolve().parent.parent / "extractions" / "integration_log.jsonl"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("record", type=int)
    ap.add_argument("quantity", type=int, nargs="?")
    ap.add_argument("--max", action="store_true", help="amend the quantity's evidence_max")
    ap.add_argument("--quote", required=True)
    ap.add_argument("--reason", required=True)
    ap.add_argument("--by", default="claude-opus-5-5 (integration)")
    args = ap.parse_args()

    path = Path(args.file)
    data = json.loads(path.read_text())
    rec = data["extraction"]["records"][args.record]
    if args.max and args.quantity is None:
        ap.error("--max needs QUANTITY_INDEX")
    ev = rec["evidence"] if args.quantity is None else rec["quantities"][args.quantity]["evidence_max" if args.max else "evidence"]
    old = ev["quote"]
    ev.setdefault("original_quote", old)
    ev["quote"] = args.quote
    ev["amended"] = {"by": args.by, "reason": args.reason}
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    with LOG.open("a") as log:
        log.write(json.dumps({
            "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "file": path.name, "record": args.record, "quantity": args.quantity,
            "evidence": "evidence_max" if args.max else "evidence",
            "species": rec["species"], "field": "quote", "old": old, "new": args.quote,
            "reason": args.reason, "by": args.by,
        }, ensure_ascii=False) + "\n")
    print(f"amended {path.name} record {args.record} quantity {args.quantity}")


if __name__ == "__main__":
    main()
