"""Q2 probe (2026-11-04): ADS hit counts for five Q2 variants per discovered star; no screening, no model calls.

Rebuilt after the run from the session's scratch scripts, which were not kept (README.md). Re-running it queries
ADS's current index, so counts can differ from the ones recorded in docs/protocol.md (v9).

Usage:
    python docs/q2-probe-2026-11-04/probe.py OUT.json     # resumable; about 1,000 ADS queries
    python docs/q2-probe-2026-11-04/probe.py OUT.json --compare
"""
import collections, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
Q = json.loads((ROOT / "pipeline/queries.json").read_text())
KEY = (Path.home() / ".ads/dev_key").read_text().strip()
FLT = "collection:astronomy doctype:article property:refereed"  # no year limit

CLASS_Q1, MOL_Q1 = (  # the two field queries of Q1 (unchanged in query versions 4 and 5)
    'abs:("luminous blue variable" OR LBV OR "yellow hypergiant" OR hypergiant OR "yellow supergiant" OR "post-red supergiant" OR "red supergiant" OR RSG OR "B[e] supergiant" OR "B[e] star" OR "sgB[e]" OR "Wolf-Rayet" OR "WR star" OR "WR nebula" OR "ring nebula" OR "evolved massive star" OR "massive evolved star" OR "evolved massive binary"',
    'abs:(molecul* OR "CO" OR "carbon monoxide" OR SiO OR HCN OR HNC OR "HCO+" OR "N2H+" OR NH3 OR ammonia OR H2O OR water OR "SO" OR SO2 OR "CN" OR "H2" OR TiO OR AlO OR chemistry OR bandhead OR "band head" OR 12CO OR 13CO')
TOPIC = {
    "V0": 'abs:(molecul* OR "CO" OR 12CO OR 13CO OR SiO OR HCN OR NH3 OR ammonia OR "H2" OR H2O OR chemistry OR "SO2" OR "SO" OR submillimeter OR millimeter OR ALMA OR IRAM OR APEX OR SMA OR "Plateau de Bure" OR NOEMA OR Herschel OR JWST OR Spitzer)',
    "V1": 'abs:(molecul* OR "CO" OR 12CO OR 13CO OR SiO OR HCN OR NH3 OR ammonia OR "H2" OR H2O OR chemistry OR "SO2" OR "SO")',
    "V2": MOL_Q1 + " OR maser OR masers)",
}
CONTEXT = CLASS_Q1 + " OR supergiant OR supergiants)"
KEEP = {"HD", "HR", "HIP", "IRAS", "IRC", "RAFGL", "AFGL", "CRL", "MWC", "Hen", "WR", "V*", "*", "NAME", "OH", "**"}
LEFT_OUT = {"<rCMa", "a Ori", "A Vel", "W 75"}  # garbled by a text layer; W 75: a star-forming region too
EXACT = {"MY Cep"}  # "my" is an ADS stopword
STOP = {"a", "an", "as", "at", "be", "by", "in", "is", "it", "my", "no", "of", "on", "or", "the", "to"}
COMMON = {"Antares"}


def names(star):
    n = set(star.get("names_seen", [])) | {star.get("name") or "", star.get("simbad_id") or ""}
    n |= {a for a in star.get("aliases", []) if a.split()[0] in KEEP}
    n = {re.sub(r"\s+", " ", re.sub(r"^(NAME|V\*|\*\*|\*)\s+", "", x)).strip() for x in n}
    return sorted(x for x in n if len(x) > 2 and x not in LEFT_OUT and not re.fullmatch(r"AS \d+|F\d+", x))


def context(n):
    first = n.split()[0].lower()
    return (re.fullmatch(r"[A-Za-z]\s?\d+[A-Za-z]?", n) is not None
            or (len(n.split()) > 1 and ((len(first) == 1 and first.isascii() and first.isalpha()) or first in STOP))
            or n in COMMON)


def phrase(ns):
    plain = " OR ".join('"' + n.replace('"', "") + '"' for n in ns if n not in EXACT)
    exact = " OR ".join(f'=title:"{n}" OR =abs:"{n}"' for n in ns if n in EXACT)
    return " OR ".join(x for x in (plain and f"title:({plain}) OR abs:({plain})", exact) if x)


def ads(q):
    docs, start = [], 0
    while True:
        url = "https://api.adsabs.harvard.edu/v1/search/query?" + urllib.parse.urlencode(
            {"q": q, "fl": "bibcode,year,title", "rows": 2000, "start": start, "sort": "bibcode asc"})
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {KEY}"})
        for attempt in range(4):
            try:
                resp = json.load(urllib.request.urlopen(req, timeout=60))["response"]
                break
            except Exception as e:
                print("retry", e, file=sys.stderr, flush=True); time.sleep(5 * (attempt + 1))
        else:
            raise RuntimeError(q)
        docs += resp["docs"]; start += len(resp["docs"])
        if not resp["docs"] or start >= resp["numFound"]:
            return [[d["bibcode"], d.get("year"), (d.get("title") or [""])[0]] for d in docs]


def run(out_path):
    stars = json.loads((ROOT / "pipeline/stars.json").read_text())
    out = json.loads(out_path.read_text()) if out_path.exists() else {}
    for i, s in enumerate(stars):
        ns = names(s)
        if s["id"] in out or not ns:
            out.setdefault(s["id"], {"names": ns, "context": [], **{v: [] for v in ("V0", "V1", "V2", "V3a", "V3b")}})
            continue
        ctx = [n for n in ns if context(n)]
        rec = {"names": ns, "context": ctx}
        for v, topic in TOPIC.items():
            rec[v] = ads(f"{FLT} ({phrase(ns)}) {topic}")
        rec["V3a"] = ads(f"{FLT} -collection:earthscience ({phrase(ns)}) {TOPIC['V2']}")
        plain = [n for n in ns if n not in ctx]
        parts = ([f"({phrase(plain)})"] if plain else []) + ([f"(({phrase(ctx)}) {CONTEXT})"] if ctx else [])
        rec["V3b"] = ads(f"{FLT} -collection:earthscience ({' OR '.join(parts)}) {TOPIC['V2']}") if ctx else rec["V3a"]
        out[s["id"]] = rec
        out_path.write_text(json.dumps(out))
        print(i, s["id"], *(len(rec[v]) for v in ("V0", "V1", "V2", "V3a", "V3b")), file=sys.stderr, flush=True)


def compare(out_path):
    P = json.loads(out_path.read_text())
    stars = {s["id"]: s for s in json.loads((ROOT / "pipeline/stars.json").read_text())}
    seen = {h["bibcode"] for f in (ROOT / "corpus/years").glob("*/ads_results.json") for h in json.loads(f.read_text())["hits"]}
    pairs = [(sid, b) for sid in P for b in stars[sid].get("found_in", [])]
    print("| Variant | Unique | Phase-1 hits | New | <1975 | 1975–99 | 2000–26 | Recall |\n|---|---:|---:|---:|---:|---:|---:|---:|")
    for v in ("V0", "V1", "V2", "V3a", "V3b"):
        allh = {b: int(y) for r in P.values() for b, y, _ in r[v]}
        new = {b: y for b, y in allh.items() if b not in seen}
        era = collections.Counter("<1975" if y < 1975 else "1975-99" if y < 2000 else "2000-26" for y in new.values())
        got = sum(1 for sid, b in pairs if b in {h[0] for h in P[sid][v]})
        print(f"| {v} | {len(allh)} | {len(allh) - len(new)} | {len(new)} | {era['<1975']} | {era['1975-99']} | {era['2000-26']} | {got}/{len(pairs)} |")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    compare(out) if "--compare" in sys.argv else run(out)
