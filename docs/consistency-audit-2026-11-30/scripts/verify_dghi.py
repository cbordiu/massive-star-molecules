"""Verify suspected issues in Categories D, G, H, I against corpus/text/<bibcode>.md."""

import re
from common import ROOT, load_atlas, load_extractions

TEXT_DIR = ROOT / "corpus" / "text"


def get_pages(bib: str) -> dict[int, str]:
    for ext in (".md", ".layout.txt", ".txt"):
        p = TEXT_DIR / f"{bib}{ext}"
        if p.exists():
            txt = p.read_text(errors="replace")
            parts = re.split(r"\n?=== PAGE (\d+) ===\n?", txt)
            return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return {}


def search_paper(bib: str, pattern: str, max_hits: int = 5):
    pages = get_pages(bib)
    rx = re.compile(pattern, re.I)
    hits = 0
    for pno, ptxt in sorted(pages.items()):
        for line in ptxt.splitlines():
            if rx.search(line):
                print(f"  [{bib} p.{pno}] {line.strip()[:260]}")
                hits += 1
                if hits >= max_hits:
                    return


def main():
    atlas = load_atlas()
    exts = load_extractions()

    print("=== CATEGORY D: Check papers where observations/searches/components toward target or massive stars were excluded ===")
    d_checks = [
        ("2017AJ....154..186K", r"APEX|interstellar|CO|SiO|CS"),
        ("1978ApJ...224..512S", r"v\s*=\s*0|Orion|Table 1"),
        ("1988ApJ...330..374N", r"Table 2|VY CMa|HCO|SiO|SO|CS|HNC"),
        ("2001A&A...366..146R", r"C18O|component A|ambient"),
        ("2002AJ....124.2920N", r"narrow|interstellar|broad"),
        ("2004A&A...421.1149O", r"OH|CO|CN|photospheric"),
        ("2005ApJS..157..138N", r"CO\b|interstellar|CH\b|OH\b"),
        ("2006A&A...454L.107M", r"pointing|CO\b|3-2"),
        ("2008ApJ...676.1016D", r"NIRSPEC|CO\b|photospheric"),
        ("2009A&A...503..183O", r"HF|Ti|MR K|VINCI"),
        ("2010A&A...511A..51C", r"CO\b|opacity|water"),
        ("2010PASJ...62..391D", r"CO\b|J=1-0|interstellar|northern|St2-17"),
        ("2012A&A...540A.121D", r"C1|HD 117797|-40\.7|-29\.3"),
        ("2012A&A...541A..36V", r"H13CN|X 18|X18|Table 3"),
        ("2012A&A...545A..89V", r"Cloud 1|Cloud 2|foreground"),
        ("2012ApJ...751...68L", r"core I|-50\s*km|foreground"),
        ("2013A&A...549A...6K", r"TiO|photospheric|absorption"),
        ("2014A&A...561A..47O", r"Ori|Sco|photospheric|MARCS"),
        ("2014AJ....147...18B", r"foreground|13CO|H2CO"),
        ("2014MNRAS.437..843G", r"TiO|VO|SALT|photospheric"),
        ("2015A&A...574A.139W", r"RCW|interstellar|-40"),
        ("2015A&A...575A..50A", r"183589|AGB|compact"),
        ("2017A&A...597A..99W", r"interstellar|-50"),
        ("2017MNRAS.468.2416M", r"WR19|ice|CO2|ISM|interstellar"),
        ("2019MNRAS.482.1651B", r"C18O|southeastern|unrelated"),
        ("2019MNRAS.490.1570B", r"-9\s*km|foreground"),
        ("2020ApJ...892L..23M", r"13CS|NH2|foreground"),
        ("2020ApJ...901...22S", r"PH\b|VY CMa"),
        ("2021MNRAS.500.5500B", r"C1|C2|C3|ambient|interstellar"),
        ("2022MNRAS.517...47A", r"telluric|O3|CH2Cl2"),
        ("2023A&A...674A.125B", r"ACA|VY CMa"),
        ("2025MNRAS.541.4049K", r"013242|photospheric|J004341|J0133"),
        ("2026A&A...709A..83K", r"MATISSE|L-band|FORS2"),
    ]
    for bib, pat in d_checks:
        search_paper(bib, pat, max_hits=4)

    print("\n=== CATEGORY G: Check ALL first_detection_claim=True records where quote lacks 'first'/'new'/'discover' ===")
    for r in atlas["records"]:
        if not r.get("first_detection_claim"):
            continue
        q = (r.get("evidence") or {}).get("quote", "")
        if not re.search(r"\b(first|new|newly|discover|unequivocal|not been reported|never|hitherto|previously undetected)\b", q, re.I):
            bib = r["bibcode"]
            sp = r["species"]
            pages = get_pages(bib)
            found_first = []
            for pno, ptxt in sorted(pages.items()):
                for line in ptxt.splitlines():
                    if re.search(r"\b(first|new|newly|discover|never before|first time|not previously)\b", line, re.I) and (
                        sp.lower() in line.lower() or r["species_raw"].lower() in line.lower() or "band" in line.lower() or "maser" in line.lower() or "ammonia" in line.lower() or "water" in line.lower() or "fullerene" in line.lower() or "molecule" in line.lower()
                    ):
                        found_first.append((pno, line.strip()[:200]))
            print(f"  CLAIM_CHECK {r['id']} ({r['star']} {sp}, status={r['status']}): paper_first_hits={len(found_first)}")
            for pno, ln in found_first[:3]:
                print(f"    p.{pno}: {ln}")

    print("\n=== CATEGORY H: Check suspect stellar_parameters in paper texts ===")
    for bib, pat in [
        ("2013ApJ...778...22A", r"mass[- ]loss|M_sun|M⊙|10\s*-\s*4"),
        ("2018ApJ...856..169Z", r"2\.6.*10|Table 1|NML Cyg"),
        ("1981ApJ...248..638L", r"-68|68\s*km"),
        ("2009BAAA...52..139D", r"2,37|2\.37|kpc"),
        ("2012A&A...548A..72C", r"4\.2|Teff|effective"),
        ("2015AJ....149...13M", r"4\.22|4\.47|Teff|Table 3"),
        ("2009A&A...508..759C", r"-4\.2|mass[- ]loss"),
        ("2023A&A...669A..76G", r"-5\.50|-5\.0|Mdot|mass"),
        ("2001A&A...377..868B", r"580|700|Table 1"),
        ("1989A&A...210..225N", r"3400|1900|Table 1|NML Cyg"),
    ]:
        search_paper(bib, pat, max_hits=4)


if __name__ == "__main__":
    main()
