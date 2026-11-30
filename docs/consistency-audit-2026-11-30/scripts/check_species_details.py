"""Inspect records of unusual or notable species in atlas.js and extractions."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas, load_extractions

CHECK_KEYS = {
    "HO2", "HO3", "HDO", "HOCO+", "HOSO+", "HCS", "YO", "FeH", "SiH", "PS",
    "C2", "C3", "50TiO2", "SO17O", "SO18O", "NNH+", "PAH", "C60", "OH+", "CH+", "CO+", "SH+", "SO+", "NH+",
}


def main() -> None:
    atlas = load_atlas()
    for r in atlas["records"]:
        if r["species"] in CHECK_KEYS or r["species_raw"] in ("H2(17)O", "H2(18)O"):
            print(
                f"{r['id']:32s} | raw={r['species_raw']!r:12s} -> key={r['species']!r:8s} | "
                f"status={r['status']:12s} | trans={r['transitions']} | quote={r['evidence']['quote'][:140]!r}"
            )

    # Also check excluded papers or dropped targets in extractions just in case
    extractions = load_extractions()
    print("\n--- Checking all extractions for unusual species strings ---")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        for i, r in enumerate(ext.get("records", [])):
            sp = r.get("species", "")
            if any(c in sp for c in ("(", ")", " ", "/", ",", "?", "*", "[")) or sp in CHECK_KEYS:
                print(f"EXT {bib} #{i} ({ext.get('eligibility', {}).get('decision')}): target={r.get('target')!r} sp={sp!r} status={r.get('status')} quote={r['evidence']['quote'][:100]!r}")


if __name__ == "__main__":
    main()
