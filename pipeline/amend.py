"""Amend an extraction during integration, keeping what the extractor said.

Three amendments, each appended to extractions/integration_log.jsonl with its reason, so the atlas
always shows what the extractor said and what the integrator changed:

- a quote: the model's quote is preserved as `original_quote`;
- a record field (species, status or transitions, e.g. an isotopologue the OCR text lost): the old
  value is preserved in the record's `amended_fields`;
- a quantity the extractor left out (e.g. a table value the OCR text garbled): it is checked against
  the contract's quantity schema, appended to the record and marked `added`;
- a quantity replaced (e.g. a single value that should be the paper's range): the extractor's
  quantity is preserved in the new one's `replaced.original`;
- a quantity dropped (e.g. a model assumption read as a measurement): it moves, with the reason, to
  the record's `dropped_quantities`.

Usage:
    python pipeline/amend.py FILE RECORD_INDEX [QUANTITY_INDEX] [--max] --quote "..." --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX --set FIELD=VALUE --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX --add-quantity '{"kind": ...}' --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX QUANTITY_INDEX --replace-quantity '{"kind": ...}' --reason "..."
    python pipeline/amend.py FILE RECORD_INDEX QUANTITY_INDEX --drop-quantity --reason "..."
--set transitions takes a JSON list, e.g. --set 'transitions=["616-523"]'.
Indices are 0-based; omit QUANTITY_INDEX to amend the record's own evidence.
--max amends the quantity's `evidence_max` (the maximum of a range) instead of its `evidence`.
"""

import argparse
import datetime as dt
import json
from pathlib import Path

import jsonschema

LOG = Path(__file__).resolve().parent.parent / "extractions" / "integration_log.jsonl"
SCHEMA = Path(__file__).resolve().parent / "schema.json"
FIELDS = ("species", "status", "transitions")  # record fields an amendment may correct; anything else is a re-extraction


def amend_quote(rec: dict, quantity: int | None, use_max: bool, quote: str, by: str, reason: str) -> dict:
    ev = rec["evidence"] if quantity is None else rec["quantities"][quantity]["evidence_max" if use_max else "evidence"]
    old = ev["quote"]
    ev.setdefault("original_quote", old)
    ev["quote"] = quote
    ev["amended"] = {"by": by, "reason": reason}
    return {"quantity": quantity, "evidence": "evidence_max" if use_max else "evidence",
            "field": "quote", "old": old, "new": quote}


def amend_field(rec: dict, field: str, value: str, by: str, reason: str) -> dict:
    if field not in FIELDS:
        raise ValueError(f"--set amends only {', '.join(FIELDS)}, not {field!r}")
    item = json.loads(SCHEMA.read_text())["properties"]["records"]["items"]["properties"][field]
    jsonschema.validate(value, item)
    old = rec[field]
    if old == value:
        raise ValueError(f"{field} is already {value!r}")
    prev = rec.setdefault("amended_fields", {}).get(field, {})
    rec["amended_fields"][field] = {"original": prev.get("original", old), "by": by, "reason": reason}
    rec[field] = value
    return {"field": field, "old": old, "new": value}


def quantity_schema() -> dict:
    return json.loads(SCHEMA.read_text())["properties"]["records"]["items"]["properties"]["quantities"]["items"]


def add_quantity(rec: dict, quantity: dict, by: str, reason: str) -> dict:
    jsonschema.validate(quantity, quantity_schema())
    rec["quantities"].append({**quantity, "added": {"by": by, "reason": reason}})
    return {"quantity": len(rec["quantities"]) - 1, "field": "quantity", "old": None, "new": quantity}


def replace_quantity(rec: dict, index: int, quantity: dict, by: str, reason: str) -> dict:
    jsonschema.validate(quantity, quantity_schema())
    old = rec["quantities"][index]
    original = old.get("replaced", {}).get("original", old)
    rec["quantities"][index] = {**quantity, "replaced": {"original": original, "by": by, "reason": reason}}
    return {"quantity": index, "field": "quantity", "old": old, "new": quantity}


def drop_quantity(rec: dict, index: int, by: str, reason: str) -> dict:
    old = rec["quantities"].pop(index)
    rec.setdefault("dropped_quantities", []).append({**old, "dropped": {"by": by, "reason": reason}})
    return {"quantity": index, "field": "quantity", "old": old, "new": None}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("record", type=int)
    ap.add_argument("quantity", type=int, nargs="?")
    ap.add_argument("--max", action="store_true", help="amend the quantity's evidence_max")
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--quote")
    what.add_argument("--set", metavar="FIELD=VALUE", help=f"correct a record field ({', '.join(FIELDS)})")
    what.add_argument("--add-quantity", metavar="JSON", help="add a quantity the extractor left out")
    what.add_argument("--replace-quantity", metavar="JSON", help="replace quantity QUANTITY_INDEX")
    what.add_argument("--drop-quantity", action="store_true", help="drop quantity QUANTITY_INDEX")
    ap.add_argument("--reason", required=True)
    ap.add_argument("--by", default="claude-opus-5-5 (integration)")
    args = ap.parse_args()

    path = Path(args.file)
    data = json.loads(path.read_text())
    rec = data["extraction"]["records"][args.record]
    if args.max and args.quantity is None:
        ap.error("--max needs QUANTITY_INDEX")
    if args.max and args.quote is None:
        ap.error("--max goes with --quote")
    if (args.quantity is not None) != bool(args.replace_quantity or args.drop_quantity) and not args.quote:
        ap.error("--replace-quantity and --drop-quantity need QUANTITY_INDEX; --set and --add-quantity take none")
    species = rec["species"]
    try:
        if args.quote is not None:
            entry = amend_quote(rec, args.quantity, args.max, args.quote, args.by, args.reason)
        elif args.set:
            field, sep, value = args.set.partition("=")
            if not sep:
                ap.error("--set takes FIELD=VALUE")
            entry = amend_field(rec, field, json.loads(value) if field == "transitions" else value, args.by, args.reason)
        elif args.add_quantity:
            entry = add_quantity(rec, json.loads(args.add_quantity), args.by, args.reason)
        elif args.replace_quantity:
            entry = replace_quantity(rec, args.quantity, json.loads(args.replace_quantity), args.by, args.reason)
        else:
            entry = drop_quantity(rec, args.quantity, args.by, args.reason)
    except (ValueError, IndexError, jsonschema.ValidationError) as e:
        ap.error(str(e).splitlines()[0])
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    with LOG.open("a") as log:
        log.write(json.dumps({
            "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "file": path.name, "record": args.record, "quantity": None, "species": species,
            **entry, "reason": args.reason, "by": args.by,
        }, ensure_ascii=False) + "\n")
    print(f"amended {path.name} record {args.record}: {entry['field']}")


if __name__ == "__main__":
    main()
