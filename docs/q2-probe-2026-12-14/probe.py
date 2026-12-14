"""Q2 probe (2026-12-14, under query version 5): what restoring the band/facility terms of query version 4, and adding molecule terms
for species the atlas holds but Q2 does not name, would add. ADS counts only; no screening, no model calls.
Per star, two queries with the current name rule and years: the current Q2 (baseline) and Q2 with both term
groups (wide). New = in wide, not in baseline, not in any year's ads_results.json."""
import json, sys, copy
from pathlib import Path
ROOT = Path("/home/cbordiu/Repositories/cse-atlas")
sys.path.insert(0, str(ROOT / "pipeline"))
import search
FAC = ['submillimeter', 'millimeter', 'ALMA', 'IRAM', 'APEX', 'SMA', '"Plateau de Bure"', 'NOEMA', 'Herschel', 'JWST', 'Spitzer']
MOL = ['OH', 'hydroxyl', 'SiS', '"CS"', 'NaCl', '"PN"', 'H2S', '"PO"', '"NS"', 'AlOH', '"VO"', 'ScO', 'TiO2', 'PAH',
       '"CH+"', '"CH"', 'CH3OH', 'methanol', 'CO2', '"NH"', '"H3O+"', 'KCl', 'HCl', 'OCS', 'AlCl', 'HNCO', 'C2H', 'AlF',
       '"SH"', '"YO"', 'HC3N', 'NH2', 'SiN', 'H2CO', 'C60', 'fullerene']
Q = json.loads((ROOT / "pipeline/queries.json").read_text())
rules = json.loads((ROOT / "pipeline/q2_names.json").read_text())
W = copy.deepcopy(Q); W["Q2_topic"] = Q["Q2_topic"][:-1] + " OR " + " OR ".join(FAC + MOL) + ")"
out_path = Path(sys.argv[1]); out = json.loads(out_path.read_text()) if out_path.exists() else {}
search.FIELDS = "bibcode,title,abstract,keyword,year"
for i, s in enumerate(json.loads((ROOT / "pipeline/stars.json").read_text()), 1):
    if s["id"] in out: continue
    n = search.q2_names(s, rules)
    qb, qw = (search.q2_query(x, n["names"], n["context"], rules) for x in (Q, W))
    base = [d["bibcode"] for d in search.ads(qb)] if qb else []
    wide = search.ads(qw) if qw else []
    out[s["id"]] = {"base": base, "wide": [{k: d.get(k) for k in ("bibcode", "year", "title", "abstract", "keyword")} for d in wide]}
    out_path.write_text(json.dumps(out))
    print(i, s["id"], len(base), len(wide), flush=True)
print("done", flush=True)
