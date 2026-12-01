"""Amend an extraction during integration, keeping what the extractor said.

Three amendments, each appended to extractions/integration_log.jsonl with its reason, so the atlas
always shows what the extractor said and what the integrator changed:

- a quote: the model's quote is preserved as `original_quote`;
- a record field (species, status, emission, transitions, facility or the searches it points to,
  e.g. an isotopologue the OCR text lost): the old value is preserved in the record's `amended_fields`
  (an `emission` absent from a record made before protocol v5 is preserved as "");
- a search field (spectral coverage, facility, sensitivity, beam or targets, e.g. a range the OCR text merged):
  the old value is preserved in the search's `amended_fields`;
- a quantity the extractor left out (e.g. a table value the OCR text garbled): it is checked against
  the contract's quantity schema, appended to the record and marked `added`;
- a quantity replaced (e.g. a single value that should be the paper's range): the extractor's
  quantity is preserved in the new one's `replaced.original`;
- a quantity dropped (e.g. a model assumption read as a measurement): it moves, with the reason, to
  the record's `dropped_quantities`;
- a record added (e.g. a species in a table the OCR text garbled): it is checked against the
  contract's record schema, appended and marked `added`;
- a search added (e.g. one the extractor left out with gas it judged out of scope): it is checked
  against the contract's search schema, appended to `observations` and marked `added`;
- a record dropped (e.g. a species the paper names only as a blend on another line): it moves, with
  the reason, to the extraction's `dropped_records`; the records after it move up one index;
- a cited stellar parameter's field (kind, value, unit, limit, numeric or note, e.g. an infall velocity
  filed as an expansion velocity): the old value is preserved in the parameter's `amended_fields`;
- a cited stellar parameter dropped (e.g. a gas layer's mass filed as the star's mass, with no kind in
  the contract that fits): it moves, with the reason, to the extraction's `dropped_parameters`;
- the eligibility decision changed (e.g. gas the paper does not tie to the star, EX-ISM): checked
  against the contract, with the extractor's decision kept in `eligibility.amended.original`.

Usage:
    python pipeline/amend.py FILE RECORD_INDEX [QUANTITY_INDEX] [--max] --quote "..." --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX --set FIELD=VALUE --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX --add-quantity '{"kind": ...}' --reason "..." [--by NAME]
    python pipeline/amend.py FILE RECORD_INDEX QUANTITY_INDEX --replace-quantity '{"kind": ...}' --reason "..."
    python pipeline/amend.py FILE RECORD_INDEX QUANTITY_INDEX --drop-quantity --reason "..."
    python pipeline/amend.py FILE --add-record '{"target": ...}' --reason "..."
    python pipeline/amend.py FILE --add-observation '{"targets": ...}' --reason "..."
    python pipeline/amend.py FILE --set-observation SEARCH_INDEX FIELD=VALUE --reason "..."
    python pipeline/amend.py FILE --drop-parameter PARAMETER_INDEX --reason "..."
    python pipeline/amend.py FILE --set-parameter PARAMETER_INDEX FIELD=VALUE --reason "..."
--set first_detection_claim takes true or false; --set-parameter numeric takes a number or null.
    python pipeline/amend.py FILE --drop-record RECORD_INDEX --reason "..."
    python pipeline/amend.py FILE --set-eligibility '{"decision": "exclude", ...}' --reason "..."
--set transitions and --set observations take a JSON list, e.g. --set 'transitions=["616-523"]',
--set 'observations=[1, 2]' (indices into the paper's searches).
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
# record fields an amendment may correct; anything else is a re-extraction
FIELDS = ("species", "status", "emission", "transitions", "facility", "observations", "first_detection_claim")
PARAM_FIELDS = ("param", "value", "unit", "limit", "numeric", "note")  # stellar-parameter fields an amendment may correct
SEARCH_FIELDS = ("spectral_coverage", "facility", "sensitivity", "beam", "targets")  # search fields an amendment may correct
JSON_FIELDS = ("transitions", "observations", "first_detection_claim")  # given on the command line as JSON


def amend_quote(rec: dict, quantity: int | None, use_max: bool, quote: str, by: str, reason: str) -> dict:
    ev = rec["evidence"] if quantity is None else rec["quantities"][quantity]["evidence_max" if use_max else "evidence"]
    old = ev["quote"]
    ev.setdefault("original_quote", old)
    ev["quote"] = quote
    ev["amended"] = {"by": by, "reason": reason}
    return {"quantity": quantity, "evidence": "evidence_max" if use_max else "evidence",
            "field": "quote", "old": old, "new": quote}


def amend_field(rec: dict, field: str, value, by: str, reason: str, n_searches: int | None = None) -> dict:
    """`n_searches`: how many searches the paper records, to check the indices of an `observations` value."""
    if field not in FIELDS:
        raise ValueError(f"--set amends only {', '.join(FIELDS)}, not {field!r}")
    item = json.loads(SCHEMA.read_text())["properties"]["records"]["items"]["properties"][field]
    jsonschema.validate(value, item)
    if field == "observations" and any(not 0 <= i < (n_searches or 0) for i in value):
        raise ValueError(f"observations {value} point outside the paper's {n_searches or 0} searches")
    old = rec.get(field, [] if field == "observations" else "")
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


def record_schema() -> dict:
    return json.loads(SCHEMA.read_text())["properties"]["records"]["items"]


def add_record(ext: dict, record: dict, by: str, reason: str) -> dict:
    jsonschema.validate(record, record_schema())
    if record["target"] not in ext.get("targets", []):
        raise ValueError(f"target {record['target']!r} is not one of the paper's targets {ext.get('targets')}")
    ext["records"].append({**record, "added": {"by": by, "reason": reason}})
    return {"record": len(ext["records"]) - 1, "species": record["species"], "field": "record", "old": None, "new": record}


def amend_search(ext: dict, index: int, field: str, value: str, by: str, reason: str) -> dict:
    if field not in SEARCH_FIELDS:
        raise ValueError(f"--set-observation amends only {', '.join(SEARCH_FIELDS)}, not {field!r}")
    obs = ext["observations"][index]
    if field == "targets":  # a JSON list of the paper's targets, as written
        value = json.loads(value) if isinstance(value, str) else value
        if not value or (unknown := [t for t in value if t not in ext.get("targets", [])]):
            raise ValueError(f"targets {value} must be among the paper's targets {ext.get('targets')}")
    old = obs[field]
    if old == value:
        raise ValueError(f"{field} is already {value!r}")
    prev = obs.setdefault("amended_fields", {}).get(field, {})
    obs["amended_fields"][field] = {"original": prev.get("original", old), "by": by, "reason": reason}
    obs[field] = value
    return {"record": None, "species": None, "observation": index, "field": field, "old": old, "new": value}


def add_observation(ext: dict, obs: dict, by: str, reason: str) -> dict:
    jsonschema.validate(obs, json.loads(SCHEMA.read_text())["properties"]["observations"]["items"])
    if unknown := [t for t in obs["targets"] if t not in ext.get("targets", [])]:
        raise ValueError(f"targets {unknown} are not among the paper's targets {ext.get('targets')}")
    ext.setdefault("observations", []).append({**obs, "added": {"by": by, "reason": reason}})
    return {"record": None, "species": None, "observation": len(ext["observations"]) - 1,
            "field": "observation", "old": None, "new": obs}


def drop_record(ext: dict, index: int, by: str, reason: str) -> dict:
    old = ext["records"].pop(index)
    ext.setdefault("dropped_records", []).append({**old, "dropped": {"by": by, "reason": reason}})
    return {"record": index, "species": old["species"], "field": "record", "old": old, "new": None}


def amend_parameter(ext: dict, index: int, field: str, value, by: str, reason: str) -> dict:
    if field not in PARAM_FIELDS:
        raise ValueError(f"--set-parameter amends only {', '.join(PARAM_FIELDS)}, not {field!r}")
    if field == "numeric" and isinstance(value, str):
        value = json.loads(value)
    item = json.loads(SCHEMA.read_text())["properties"]["stellar_parameters"]["items"]["properties"][field]
    jsonschema.validate(value, item)
    sp = ext["stellar_parameters"][index]
    old = sp.get(field)
    if old == value:
        raise ValueError(f"{field} is already {value!r}")
    prev = sp.setdefault("amended_fields", {}).get(field, {})
    sp["amended_fields"][field] = {"original": prev.get("original", old), "by": by, "reason": reason}
    sp[field] = value
    return {"record": None, "species": None, "parameter": index, "field": field, "old": old, "new": value}


def drop_parameter(ext: dict, index: int, by: str, reason: str) -> dict:
    old = ext["stellar_parameters"].pop(index)
    ext.setdefault("dropped_parameters", []).append({**old, "dropped": {"by": by, "reason": reason}})
    return {"record": None, "species": None, "parameter": index, "field": "stellar_parameter", "old": old, "new": None}


def set_eligibility(ext: dict, elig: dict, by: str, reason: str) -> dict:
    jsonschema.validate(elig, json.loads(SCHEMA.read_text())["properties"]["eligibility"])
    if (elig["decision"] == "include") != (elig["code"] == "IN"):
        raise ValueError("code IN goes with decision include, an EX- code with exclude")
    old = {k: v for k, v in ext["eligibility"].items() if k not in ("amended", "audit")}
    original = ext["eligibility"].get("amended", {}).get("original", old)
    ext["eligibility"] = {**elig, "amended": {"original": original, "by": by, "reason": reason}}
    return {"record": None, "species": None, "field": "eligibility", "old": old, "new": elig}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("record", type=int, nargs="?")
    ap.add_argument("quantity", type=int, nargs="?")
    ap.add_argument("--max", action="store_true", help="amend the quantity's evidence_max")
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--quote")
    what.add_argument("--set", metavar="FIELD=VALUE", help=f"correct a record field ({', '.join(FIELDS)})")
    what.add_argument("--add-quantity", metavar="JSON", help="add a quantity the extractor left out")
    what.add_argument("--replace-quantity", metavar="JSON", help="replace quantity QUANTITY_INDEX")
    what.add_argument("--drop-quantity", action="store_true", help="drop quantity QUANTITY_INDEX")
    what.add_argument("--add-record", metavar="JSON", help="add a record the extractor left out (no RECORD_INDEX)")
    what.add_argument("--add-observation", metavar="JSON", help="add a search the extractor left out (no RECORD_INDEX)")
    what.add_argument("--set-observation", nargs=2, metavar=("SEARCH_INDEX", "FIELD=VALUE"),
                      help=f"correct a search field ({', '.join(SEARCH_FIELDS)}; no RECORD_INDEX)")
    what.add_argument("--drop-record", metavar="RECORD_INDEX", type=int,
                      help="drop a record that should not exist (no positional RECORD_INDEX)")
    what.add_argument("--set-parameter", nargs=2, metavar=("PARAMETER_INDEX", "FIELD=VALUE"),
                      help=f"correct a stellar parameter's field ({', '.join(PARAM_FIELDS)}; no RECORD_INDEX)")
    what.add_argument("--drop-parameter", metavar="PARAMETER_INDEX", type=int,
                      help="drop a cited stellar parameter (index into stellar_parameters; no RECORD_INDEX)")
    what.add_argument("--set-eligibility", metavar="JSON", help="change the eligibility decision (no RECORD_INDEX)")
    ap.add_argument("--reason", required=True)
    ap.add_argument("--by", default="claude-opus-5-5 (integration)")
    args = ap.parse_args()

    path = Path(args.file)
    data = json.loads(path.read_text())
    ext = data["extraction"]
    paper_level = (bool(args.add_record or args.add_observation or args.set_observation or args.set_parameter
                        or args.set_eligibility)
                   or args.drop_parameter is not None or args.drop_record is not None)
    if paper_level != (args.record is None):
        ap.error("--add-record, --add-observation, --set-observation, --drop-record, --drop-parameter and "
                 "--set-eligibility take no RECORD_INDEX; every other amendment needs one")
    if paper_level:
        try:
            entry = (add_record(ext, json.loads(args.add_record), args.by, args.reason) if args.add_record
                     else add_observation(ext, json.loads(args.add_observation), args.by, args.reason) if args.add_observation
                     else amend_search(ext, int(args.set_observation[0]), *split_field(ap, args.set_observation[1]),
                                       args.by, args.reason) if args.set_observation
                     else drop_parameter(ext, args.drop_parameter, args.by, args.reason) if args.drop_parameter is not None
                     else amend_parameter(ext, int(args.set_parameter[0]), *split_field(ap, args.set_parameter[1]),
                                          args.by, args.reason) if args.set_parameter
                     else drop_record(ext, args.drop_record, args.by, args.reason) if args.drop_record is not None
                     else set_eligibility(ext, json.loads(args.set_eligibility), args.by, args.reason))
        except (ValueError, IndexError, jsonschema.ValidationError) as e:
            ap.error(str(e).splitlines()[0])
        write(path, data, {"quantity": None, **entry}, args)
        return
    rec = ext["records"][args.record]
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
            field, value = split_field(ap, args.set)
            entry = amend_field(rec, field, json.loads(value) if field in JSON_FIELDS else value, args.by, args.reason,
                                len(ext.get("observations", [])))
        elif args.add_quantity:
            entry = add_quantity(rec, json.loads(args.add_quantity), args.by, args.reason)
        elif args.replace_quantity:
            entry = replace_quantity(rec, args.quantity, json.loads(args.replace_quantity), args.by, args.reason)
        else:
            entry = drop_quantity(rec, args.quantity, args.by, args.reason)
    except (ValueError, IndexError, jsonschema.ValidationError) as e:
        ap.error(str(e).splitlines()[0])
    write(path, data, {"record": args.record, "quantity": None, "species": species, **entry}, args)


def split_field(ap, text: str) -> tuple[str, str]:
    field, sep, value = text.partition("=")
    if not sep:
        ap.error("FIELD=VALUE expected")
    return field, value


def write(path: Path, data: dict, entry: dict, args) -> None:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    with LOG.open("a") as log:
        log.write(json.dumps({
            "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "file": path.name,
            **entry, "reason": args.reason, "by": args.by,
        }, ensure_ascii=False) + "\n")
    where = (f"search {entry['observation']}" if "observation" in entry
             else f"stellar parameter {entry['parameter']}" if "parameter" in entry else f"record {entry['record']}")
    print(f"amended {path.name} {where}: {entry['field']}")


if __name__ == "__main__":
    main()
