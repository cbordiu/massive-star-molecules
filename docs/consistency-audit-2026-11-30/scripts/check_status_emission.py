"""Audit Category E: Status and emission inconsistencies across atlas.js and extractions."""

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas, load_extractions


def main() -> None:
    atlas = load_atlas()
    extractions = load_extractions()
    records = atlas["records"]

    # Map bibcode -> provenance finished date to know pre-2026-10-01 vs post-2026-10-01
    prov_date = {}
    raw_has_emission = {}
    for bib, d in extractions.items():
        prov = d.get("provenance") or {}
        prov_date[bib] = prov.get("finished", "")
        ext = d.get("extraction") or {}
        for i, r in enumerate(ext.get("records", [])):
            raw_has_emission[(bib, r.get("target"), r.get("species"), i)] = ("emission" in r, r.get("emission"))

    print("=== 1. Multiple records for the SAME (bibcode, star, species) in atlas.js ===")
    by_paper_star_sp = defaultdict(list)
    for r in records:
        by_paper_star_sp[(r["bibcode"], r["star"], r["species"])].append(r)

    for (bib, star, sp), recs in sorted(by_paper_star_sp.items()):
        if len(recs) > 1:
            statuses = [r["status"] for r in recs]
            raws = [r["species_raw"] for r in recs]
            regions = [r["region"] for r in recs]
            trans = [r["transitions"] for r in recs]
            print(f"  MULTI_REC: {bib} star={star} sp={sp} ({len(recs)} recs): statuses={statuses} raws={raws} regions={regions} trans={trans}")

    print("\n=== 2. Quote vs Status contradictions ===")
    tent_words = re.compile(
        r"\b(tentative|tentatively|marginal|marginally|possible|possibly|uncertain|unconfirmed|"
        r"inconclusive|ambiguous|doubtful|questionable|weak hint|indication of|candidate line|"
        r"blended with|contaminated by|may be due to|could be attributed)\b",
        re.I,
    )
    nondet_words = re.compile(
        r"\b(not detected|no .{0,25}detected|undetected|non-detection|nondetection|not seen|no emission|"
        r"no absorption|not observed|does not cover|do not cover|failed to detect|unable to identify|"
        r"unable to detect|no evidence|upper limit|not found|absent|negative)\b",
        re.I,
    )
    det_words = re.compile(
        r"\b(clearly detected|unequivocally detected|strong emission|bright emission|we detected|was detected|"
        r"were detected|is detected|are detected)\b",
        re.I,
    )

    for r in records:
        q = r["evidence"]["quote"]
        st = r["status"]
        if st == "detected":
            if tent_words.search(q):
                print(f"  DET_WITH_TENT_QUOTE: {r['id']} ({r['star']} {r['species']}): trans={r['transitions'][:3]} | quote={q!r}")
            if nondet_words.search(q):
                print(f"  DET_WITH_NONDET_QUOTE: {r['id']} ({r['star']} {r['species']}): trans={r['transitions'][:3]} | quote={q!r}")
        elif st == "not_detected":
            if det_words.search(q) and not nondet_words.search(q):
                print(f"  NONDET_WITH_DET_QUOTE: {r['id']} ({r['star']} {r['species']}): trans={r['transitions'][:3]} | quote={q!r}")
            if re.search(r"does not cover|do not cover|outside .{0,20}band|not covered|not observed", q, re.I):
                print(f"  NONDET_NOT_COVERED_QUOTE: {r['id']} ({r['star']} {r['species']}): trans={r['transitions'][:3]} | quote={q!r}")

    print("\n=== 3. Records whose ALL transitions are marked '(not detected)' or '(tentative)' while record status disagrees ===")
    for r in records:
        trs = r.get("transitions") or []
        if trs:
            all_nd = all(re.search(r"\bnot detected\b|\bundetected\b", t, re.I) for t in trs)
            all_tent = all(re.search(r"\btentative\b|\?", t, re.I) for t in trs)
            any_nd = any(re.search(r"\bnot detected\b|\bundetected\b", t, re.I) for t in trs)
            if r["status"] == "detected" and (all_nd or all_tent):
                print(f"  DET_BUT_ALL_TRANS_NON_DET_OR_TENT: {r['id']} ({r['star']} {r['species']}): trans={trs}")
            if r["status"] == "not_detected" and len(trs) > 1 and any_nd and not all_nd:
                print(f"  NONDET_PARTIAL_TRANS: {r['id']} ({r['star']} {r['species']}): trans={trs}")

    print("\n=== 4. Maser records with quantities (check BOTH detected/tentative AND not_detected!) ===")
    for r in records:
        if r["emission"] == "maser" and r.get("quantities"):
            print(
                f"  MASER_WITH_QTY: {r['id']} ({r['star']} {r['species']}) status={r['status']} "
                f"n_qty={len(r['quantities'])} kinds={[(q['kind'], q['limit'], q['value'], q['unit']) for q in r['quantities']]}"
            )
        elif r["emission"] == "thermal_and_maser" and r.get("quantities"):
            # Check if any quantity's method or quote says 'maser'!
            for qi, q in enumerate(r["quantities"]):
                if re.search(r"\bmaser\b", q.get("method", "") + " " + q.get("evidence", {}).get("quote", ""), re.I):
                    print(f"  BOTH_QTY_FROM_MASER_CHECK: {r['id']} qty #{qi} ({r['species']}): kind={q['kind']} val={q['value']} method={q['method']!r} quote={q['evidence']['quote'][:100]!r}")

    print("\n=== 5. `maser` on species or lines that are thermal ===")
    usual_maser_sp = {"SiO", "29SiO", "30SiO", "Si18O", "H2O", "OH", "HCN", "CH3OH"}
    for r in records:
        if r["emission"] in ("maser", "thermal_and_maser"):
            sp = r["species"]
            trs = " ; ".join(r.get("transitions") or [])
            q = r["evidence"]["quote"]
            if sp not in usual_maser_sp:
                print(f"  UNUSUAL_MASER_SPECIES: {r['id']} ({r['star']} {sp}) em={r['emission']} status={r['status']} trans={r['transitions']} quote={q!r}")
            # Also check if emission == 'maser' YET transitions include v=0 thermal lines (or pure CO/thermal lines) alongside or without masers!
            if r["emission"] == "maser":
                if sp == "SiO" and any(re.search(r"v\s*=\s*0", t) and not re.search(r"not detected", t, re.I) for t in r.get("transitions", [])):
                    print(f"  SIO_V0_MARKED_MASER_ONLY: {r['id']} ({r['star']} {sp}) status={r['status']} trans={r['transitions']} quote={q[:120]!r}")
                if not re.search(r"\bmaser|masing|mase\b", q + " " + trs + " " + r["facility"], re.I) and sp in ("HCN", "CH3OH", "29SiO", "30SiO", "SiO"):
                    # Check if SiO v>=1 or H2O 22 GHz or OH 1612/1665/1667/1720
                    if not re.search(r"v\s*=\s*[1234]|22(?:\.\d+)?\s*GHz|6\(?1,?6\)?|1612|1665|1667|1720", trs + " " + r["facility"]):
                        print(f"  MASER_WITHOUT_MASER_EVIDENCE: {r['id']} ({r['star']} {sp}) status={r['status']} trans={r['transitions']} fac={r['facility']!r} quote={q[:120]!r}")

    print("\n=== 6. `thermal` on SiO v>=1, H2O 22 GHz, OH 1612/1665/1667/1720 MHz, or quotes saying 'maser' ===")
    for r in records:
        if r["emission"] == "thermal":
            sp = r["species"]
            trs = " ; ".join(r.get("transitions") or [])
            q = r["evidence"]["quote"]
            fdate = prov_date.get(r["bibcode"], "")
            # Check classic maser transitions marked thermal:
            is_sio_v1 = sp in ("SiO", "29SiO", "30SiO", "Si18O") and bool(re.search(r"(?<!Δ)v\s*=\s*[1-4](?!\s*[-–→]\s*\d)", trs))
            is_h2o_22 = sp == "H2O" and bool(re.search(r"22(?:\.2\d*)?\s*GHz|22235|1\.35\s*cm|6\s*\(?\s*1\s*,?\s*6\s*\)?\s*[-–→]\s*5\s*\(?\s*2\s*,?\s*3\s*\)?", trs + " " + r["facility"]))
            is_oh_18cm = sp == "OH" and bool(re.search(r"\b(1612|1665|1667|1720|4660|4765|6030|6035)\b", trs + " " + r["facility"]))
            is_h2o_submm_maser = sp == "H2O" and bool(re.search(r"\b(183|321|325|658)(?:\.\d+)?\s*GHz|v2\s*=\s*1\s*1\s*\(?\s*1\s*,?\s*0", trs))
            quote_says_maser = bool(re.search(r"\bmasers?\b|\bmasing\b", q, re.I))
            if is_sio_v1 or is_h2o_22 or is_oh_18cm or (quote_says_maser and sp in usual_maser_sp) or (is_h2o_submm_maser and quote_says_maser):
                print(
                    f"  THERMAL_ON_MASER_LINE: {r['id']} ({r['star']} {sp}, status={r['status']}, finished={fdate[:10]}): "
                    f"trans={r['transitions']} | fac={r['facility']!r} | quote={q[:130]!r}"
                )


if __name__ == "__main__":
    main()
