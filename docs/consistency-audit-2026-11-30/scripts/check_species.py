"""Audit Category A: Species identity, canonicalization, isotopologues, raw-to-key mappings, groups, typos."""

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas, load_extractions

# Valid IUPAC element symbols for sanity checking parsed elements
ELEMENTS = {
    "H", "D", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Hf", "Ta",
    "W", "Re", "Os", "Ir", "Pt", "Au", "Hg", "Tl", "Pb", "Bi",
}


def atom_bag(sp_meta: dict) -> tuple | None:
    """Build a canonical bag of (element, isotope_or_None) + charge to detect synonyms/isomers."""
    if sp_meta.get("molecular_class"):
        return None
    # Reconstruct from key using build_site.py's tokenize logic or check mass + elements
    # Even simpler: import build_site tokenize via sys.path
    return None


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import build_site  # read-only import of pipeline module to inspect exact parser behavior

    atlas = load_atlas()
    extractions = load_extractions()

    species = atlas["species"]
    records = atlas["records"]

    print(f"=== Total atlas species: {len(species)} ===")
    for k, v in sorted(species.items()):
        print(
            f"  {k:14s} | parent={v['parent']:10s} | iso={str(v['isotopologue']):5s} | "
            f"charge={v['charge']:+d} | n={str(v['n_atoms']):3s} | mass={str(v['mass']):9s} | "
            f"els={','.join(v['elements']):10s} | isotopes={','.join(v['isotopes']):10s} | "
            f"fam={v['family']:15s} | name={v['name']}"
        )

    print("\n=== 1. Check invalid element symbols or n_atoms == 1 (atoms!) or mass is None ===")
    for k, v in sorted(species.items()):
        bad_els = [e for e in v["elements"] if e not in ELEMENTS]
        if bad_els or v["n_atoms"] == 1 or (v["mass"] is None and not v.get("molecular_class")):
            print(f"  FLAG_META: {k}: bad_els={bad_els}, n_atoms={v['n_atoms']}, mass={v['mass']}, meta={v}")

    print("\n=== 2. Check Deuterium (D) or unrecognised isotopes / isotopologue flag issues ===")
    for k, v in sorted(species.items()):
        if "D" in v["elements"] or re.search(r"\d{2}", k):
            print(f"  ISO_CHECK: {k} -> parent={v['parent']}, isotopologue={v['isotopologue']}, isotopes={v['isotopes']}")
        # Check if isotope of Fe, Mg, P, Ca, V, Sc, F, Cr, etc.
        for tok in build_site.tokenize(k):
            if tok[0] == "iso" and tok[1] == build_site.MAIN_ISOTOPE.get(tok[2]):
                print(f"  MAIN_ISO_LEFT_IN_KEY: {k} tok={tok}")
        # Check counts that might actually be isotopes not in MASSES
        toks = build_site.tokenize(k)
        for idx, tok in enumerate(toks):
            if tok[0] == "count" and int(tok[1]) >= 10 and not k.startswith("C60") and not k.startswith("C70"):
                print(f"  LARGE_COUNT_TOKEN: {k} -> tokens={toks}")

    print("\n=== 3. Group species by exact elemental + isotopic stoichiometry + charge ===")
    bags = defaultdict(list)
    for k, v in sorted(species.items()):
        if v.get("molecular_class"):
            continue
        toks = build_site.tokenize(k)
        atoms = []
        pending_iso = None
        charge = 0
        for t in toks:
            if t[0] == "iso":
                pending_iso = t[1]
            elif t[0] == "el":
                # Treat D as (H, '2') in a secondary check too, first keep exact element
                atoms.append((t[1], pending_iso))
                pending_iso = None
            elif t[0] == "count":
                atoms.extend([atoms[-1]] * (int(t[1]) - 1))
            elif t[0] == "charge":
                charge += 1 if t[1] == "+" else -1
        sig = (tuple(sorted((el, iso or "") for el, iso in atoms)), charge)
        bags[sig].append(k)

    for sig, keys in sorted(bags.items()):
        if len(keys) > 1:
            # Find which records use each key
            usage = {
                key: [(r["bibcode"], r["star"], r["species_raw"], r["status"]) for r in records if r["species"] == key]
                for key in keys
            }
            print(f"  SAME_STOICH {keys}:")
            for key in keys:
                print(f"    {key}: {len(usage[key])} records -> {usage[key][:5]}")

    print("\n=== 4. All distinct (species_raw -> species, variant) mappings in atlas.js ===")
    raw_map = defaultdict(list)
    for r in records:
        raw_map[(r["species_raw"], r["species"], r["variant"])].append((r["bibcode"], r["star"], r["id"]))
    for (raw, key, var), recs in sorted(raw_map.items()):
        if raw != key:
            print(f"  RAW_DIFF: {raw!r:30s} -> key={key!r:14s} variant={var!r:10s} (n={len(recs)}, e.g. {recs[0]})")

    print("\n=== 5. Skipped species in atlas.js papers & all species in raw extractions ===")
    for p in atlas["papers"]:
        for star, info in p.get("by_star", {}).items():
            if info.get("skipped_species"):
                print(f"  SKIPPED_IN_ATLAS: {p['bibcode']} star={star}: {info['skipped_species']}")

    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        for i, r in enumerate(ext.get("records", [])):
            raw = r["species"]
            try:
                key, parent, var = build_site.canonical(raw)
            except ValueError as e:
                print(f"  CANONICAL_ERROR in {bib} rec #{i} target={r.get('target')!r}: raw={raw!r} ({e}) quote={r['evidence']['quote'][:120]!r}")
                continue
            # Also check if raw had parentheses or words stripped silently!
            if "(" in raw or " " in raw or "-" in raw or "/" in raw or "," in raw or "=" in raw:
                print(f"  COMPLEX_RAW in {bib} rec #{i} target={r.get('target')!r}: raw={raw!r} -> key={key!r}, parent={parent!r}, var={var!r}")


if __name__ == "__main__":
    main()
