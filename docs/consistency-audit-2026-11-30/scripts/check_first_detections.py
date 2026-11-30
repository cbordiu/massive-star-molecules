"""Audit Category G: First-detection claims vs earlier detections in the atlas, and quote verification."""

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas


def main() -> None:
    atlas = load_atlas()
    records = atlas["records"]

    # Group all records by (star, species) and also by (star, parent_species)
    by_star_sp = defaultdict(list)
    for r in records:
        by_star_sp[(r["star"], r["species"])].append(r)

    claims = [r for r in records if r.get("first_detection_claim")]
    print(f"=== Total records with first_detection_claim=True: {len(claims)} ===")

    for c in sorted(claims, key=lambda x: (x["star"], x["species"], x["year"], x["bibcode"])):
        peers = by_star_sp[(c["star"], c["species"])]
        earlier_det = [
            p for p in peers
            if p["id"] != c["id"]
            and p["status"] in ("detected", "tentative")
            and (p["year"] < c["year"] or (p["year"] == c["year"] and p["bibcode"] < c["bibcode"]))
        ]
        same_year_det = [
            p for p in peers
            if p["id"] != c["id"]
            and p["status"] in ("detected", "tentative")
            and p["year"] == c["year"]
        ]
        # Also check if status of the claim itself is NOT detected!
        if c["status"] != "detected":
            print(f"  CLAIM_NOT_DETECTED: {c['id']} status={c['status']} quote={c['evidence']['quote']!r}")
        if earlier_det:
            print(
                f"  EARLIER_DET_EXISTS: {c['id']} (year={c['year']}, star={c['star']}, sp={c['species']}, raw={c['species_raw']!r}, "
                f"em={c['emission']}, trans={c['transitions']}) "
                f"has earlier detections: {[(p['id'], p['year'], p['status'], p['emission'], p['transitions']) for p in earlier_det]}"
            )
            print(f"    Claim quote: {c['evidence']['quote']!r}")
        elif same_year_det:
            print(f"  SAME_YEAR_DET: {c['id']} alongside {[p['id'] for p in same_year_det]} | quote={c['evidence']['quote']!r}")

        # Also check whether the claim's own quote or paper actually claims first detection in THAT object (vs first in space / first RSG / first maser / first transition)!
        q = c["evidence"]["quote"]
        if not re.search(r"\b(first|new|newly|discover|unprecedented|never before|hitherto)\b", q, re.I):
            print(f"  CLAIM_NO_FIRST_WORD_IN_QUOTE: {c['id']} ({c['star']} {c['species']}): quote={q!r}")
        else:
            print(f"  ALL_CLAIM: {c['id']} ({c['star']} {c['species']}, {c['emission']}): quote={q[:150]!r}")


if __name__ == "__main__":
    main()
