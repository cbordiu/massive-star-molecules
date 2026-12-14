"""OH probe (2026-12-14, under query version 5): new hits from adding OH and hydroxyl to Q1 and Q2. Usage: oh.py OUT.json"""
import json, sys, copy, collections
from pathlib import Path
ROOT = Path("/home/cbordiu/Repositories/cse-atlas"); sys.path.insert(0, str(ROOT / "pipeline")); import search
D = Path(sys.argv[1]).parent if len(sys.argv) > 1 else Path(".")
Q = json.loads((ROOT / "pipeline/queries.json").read_text()); rules = json.loads((ROOT / "pipeline/q2_names.json").read_text())
rules["left_out"]["a Her"] = "probe"
OH = ' OR OH OR hydroxyl)'
seen = {h["bibcode"] for f in (ROOT / "corpus/years").glob("*/ads_results.json") for h in json.loads(f.read_text())["hits"]}
search.FIELDS = "bibcode,title,abstract,year"
flt = Q["filter"].format(year="1975-2026")
q1 = f'{flt} {Q["Q1"]}'; q1oh = q1[:-1] + OH
b1 = {d["bibcode"] for d in search.ads(q1)}; w1 = search.ads(q1oh)
new1 = {d["bibcode"]: d for d in w1 if d["bibcode"] not in b1 and d["bibcode"] not in seen}
print("Q1 1975-2026: current", len(b1), "(not in corpus:", len(b1 - seen), ") with OH", len(w1), "new", len(new1))
W = copy.deepcopy(Q); W["Q2_topic"] = Q["Q2_topic"][:-1] + OH
new2, per = {}, collections.Counter()
for s in json.loads((ROOT / "pipeline/stars.json").read_text()):
    n = search.q2_names(s, rules)
    qb, qw = (search.q2_query(x, n["names"], n["context"], rules) for x in (Q, W))
    if not qb: continue
    base = {d["bibcode"] for d in search.ads(qb)}
    for d in search.ads(qw):
        if d["bibcode"] not in base and d["bibcode"] not in seen and d["bibcode"] not in new1:
            new2[d["bibcode"]] = d; per[s["id"]] += 1
print("Q2 with OH: new beyond Q1+OH", len(new2), per.most_common(10))
json.dump({"q1": list(new1.values()), "q2": list(new2.values())}, open(sys.argv[1], "w"), ensure_ascii=False)
