"""Audit Category D: Searches or results left out on purpose (in paper_notes or eligibility reason)."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas, load_extractions, load_overrides

# Keywords indicating observations, searches, components, or targets were intentionally left out
LEAVE_OUT_RE = re.compile(
    r"\b(left out|not extract|excluded|omitted|dropped|out of scope|interstellar|foreground|ambient|"
    r"telluric|photospheric|comparison|only for|records cover only|records are kept only|records were extracted only|"
    r"not included|skipped|disregarded|unassociated|unrelated|line-of-sight|contaminat)\b",
    re.I,
)

# Narrower filter for observations/searches/lines/components toward the target star itself being left out!
TARGET_OBS_LEFT_OUT_RE = re.compile(
    r"\b(interstellar|foreground|ambient|photospheric|line-of-sight|contaminat|left out|not extract|"
    r"excluded from|not included|omitted|out of scope|attributed to|unrelated|swept-up|cloud)\b",
    re.I,
)


def main() -> None:
    atlas = load_atlas()
    extractions = load_extractions()
    overrides = load_overrides()

    print("=== 1. Included papers where paper_notes or eligibility.reason mention leaving out observations/data ===")
    count_all = 0
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        elig = ext.get("eligibility") or {}
        if not (d.get("ok") and elig.get("decision") == "include"):
            continue
        notes = ext.get("paper_notes", "")
        ereason = elig.get("reason", "")
        combined = f"{notes} | {ereason}"
        if LEAVE_OUT_RE.search(combined):
            count_all += 1
            # Categorize: purely non-massive sample stars left out vs target observations/components/lines left out!
            # Check if notes mention only AGB/Mira/carbon/comparison stars or ALSO molecular lines/facilities/ISM/photospheric/archival/cited!
            is_ism_or_obs = bool(re.search(
                r"\b(interstellar|foreground|ambient|photospher|telluric|diffuse|line-of-sight|contaminat|"
                r"APEX|ALMA|IRAM|JCMT|VLA|HST|ISO|Spitzer|Herschel|SEST|NANTEN|FCRAO|ATCA|CSO| Mopra|"
                r"component|absorption|band|cited|literature|archival|not new|no record|upper limit|not extract.*line|"
                r"left out|omitted)\b",
                notes,
                re.I,
            ))
            tag = "OBS_OR_ISM" if is_ism_or_obs else "SAMPLE_STARS"
            print(f"  [{tag}] {bib} targets={ext.get('targets')} n_obs={len(ext.get('observations', []))} n_rec={len(ext.get('records', []))}:")
            print(f"    notes: {notes}")
            if LEAVE_OUT_RE.search(ereason):
                print(f"    elig.reason: {ereason}")

    print(f"\nTotal included papers matching LEAVE_OUT_RE: {count_all}")

    print("\n=== 2. Dropped targets in star_overrides.json (kept paper included for other targets, or dropped sole target?) ===")
    for name, ov in sorted(overrides.items()):
        if isinstance(ov, dict) and ov.get("drop"):
            # Find which papers had this target
            bibs = [
                bib for bib, d in sorted(extractions.items())
                if d.get("ok") and (d.get("extraction") or {}).get("eligibility", {}).get("decision") == "include"
                and name in (d.get("extraction") or {}).get("targets", [])
            ]
            print(f"  DROPPED_TARGET_OVERRIDE: {name!r} in papers={bibs} | reason={ov.get('reason')}")

    print("\n=== 3. Excluded full-text papers (especially EX-ISM, EX-PHOT, EX-TARGET where an evolved massive star WAS observed) ===")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        elig = ext.get("eligibility") or {}
        if d.get("ok") and elig.get("decision") == "exclude":
            code = elig.get("code")
            if code in ("EX-ISM", "EX-PHOT") or "amended" in elig:
                print(f"  EXCLUDED_{code} {'(AMENDED)' if 'amended' in elig else ''}: {bib}: reason={elig.get('reason')!r} | notes={ext.get('paper_notes')!r}")


if __name__ == "__main__":
    main()
