"""Verify suspected issues in Categories A, B, C, E against corpus/text/<bibcode>.md."""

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


def search_paper(bib: str, pattern: str, max_hits: int = 6):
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
    print("=== CATEGORY A PAPER CHECKS ===")
    search_paper("2013A&A...551A.113K", r"isotopolog|46Ti|47Ti|49Ti|50Ti")
    search_paper("2013A&A...559A..93A", r"isotopic substitutions of water|HDO")
    search_paper("2013ApJS..209...38K", r"NNH|N2H|diazenylium")

    print("\n=== CATEGORY B PAPER CHECKS ===")
    for bib, pat in [
        ("1998IrAJ...25....7R", r"22[,.\s]*235|1\.665"),
        ("1996MNRAS.282..665R", r"22\.235"),
        ("2011A&A...532A.138T", r"4770|6825|UVES"),
        ("2013A&A...549A...6K", r"6460|8315|83 15"),
        ("2007Natur.447.1094Z", r"75.*270|3\s*mm"),
        ("2009ApJS..181..473N", r"3060|10,430"),
        ("2017AJ....154..186K", r"0\.1\s*[µμu]m|GNIRS|Br"),
        ("2006ApJ...637.1040R", r"809\.8|12\.19"),
        ("2016ApJ...833...48L", r"total bandwidth|88\.63"),
        ("2018NatCo...9.2534Y", r"86\.243442|129\.363359|22\.235080"),
        ("2012AJ....144...36O", r"1\.38\s*THz|GREAT"),
        ("1986A&A...164..101W", r"4500|18000|8000|echelle"),
        ("2007PASJ...59..973Y", r"1\.73|2\.44|NICE"),
        ("2012A&A...540L..12W", r"1\.2|2\.5|Low-JHK"),
        ("2012BAAA...55..155T", r"1\.95|2\.45|SINFONI"),
        ("1988ApJ...334..639M", r"2\.0.*2\.4|FIGS"),
        ("2005ApJS..157..138N", r"1150|1650|2360"),
        ("1998Ap&SS.255..293T", r"SWS|AOT|µm|um|micron"),
        ("2022AJ....164..219D", r"ESPaDOnS|nm|Å|wavelength"),
        ("2026ApJ..1002...80H", r"E140M|ASTRAL|1424|1150|1700"),
        ("2026ApJ...999L..25D", r"G140H|G235H|G395H|NIRSpec"),
        ("2007A&A...474..599P", r"7\.5.*13\.5|MIDI"),
    ]:
        search_paper(bib, pat, max_hits=4)

    print("\n=== CATEGORY C PAPER CHECKS (unused searches & unlinked / out-of-band records) ===")
    for bib, pat in [
        ("1988ApJ...324.1071M", r"FIGS|CIGS|CPD|CD-57|S\(1\)"),
        ("2001ApJ...557..844H", r"LWS|45.*200"),
        ("2005ApJS..157..138N", r"E230M|CO|H2"),
        ("2014A&A...572A..17M", r"MR_H|H[- ]band|CO|H2O"),
        ("2016A&A...593A.112K", r"CASLEO|REOSC|TiO|CO"),
        ("2017A&A...597A...9W", r"2\.1\s*[µμu]m|MR-K|H2O|CO"),
        ("2018ApJ...869..157C", r"E230M|E230H|OH|CO|H2"),
        ("2019A&A...627A.114K", r"Band 6|220\.6|235\.2|238\.1"),
        ("2007A&A...471..551Q", r"13\s*CO|Table 1|Table 2"),
        ("2007ApJ...668L.131M", r"NaCN|NaOH|NaF"),
        ("2010ApJ...712L..93T", r"AlCl|NaOH|KOH|KCl|NaCl|AlO\b"),
        ("2013MNRAS.436.1708R", r"29SiO|30SiO"),
        ("1995ApJ...449..365G", r"J\s*=\s*2\s*-\s*1|86\s*GHz"),
        ("2007ApJ...656.1109M", r"J\s*=\s*3-2|J\s*=\s*6-5|JCMT"),
        ("2007ApJ...666L..29T", r"2\s*mm|12\s*m"),
        ("2009ApJ...697..409D", r"J=1-0|J=3-2|J=4-3|J=6-5"),
        ("2010A&A...523A..18D", r"J=1-0|IRAM|SEST|OSO|NRO"),
        ("2012AJ....144...36O", r"6\s*-\s*5|10\s*-\s*9|16\s*-\s*15|HIFI"),
        ("2013A&A...559A..93A", r"18-17|772|604|v2=1.*7-6|Table 1"),
        ("2022MNRAS.510..383A", r"13-12|15-14|Teyssier|Table 2"),
    ]:
        search_paper(bib, pat, max_hits=5)

    print("\n=== CATEGORY E PAPER CHECKS (status & emission) ===")
    for bib, pat in [
        ("2024A&A...681A..17D", r"SiO|v\s*=\s*3|maser"),
        ("2016A&A...589A..74D", r"VY CMa|maser|spike"),
        ("2018A&A...609A..67K", r"maser|SiO"),
        ("2024A&A...681A..50W", r"maser|vibrationally excited"),
        ("2025A&A...698A.179D", r"v\s*=\s*1|maser"),
        ("2022AJ....164..230S", r"maser|v=1|v=2|NO\b|HCO"),
        ("2012A&A...545A..99T", r"v=1|maser|SiO"),
        ("2014MNRAS.437..532M", r"v=1|v=2|maser|SiO"),
        ("2026A&A...714A.203D", r"30\s*SiO|v=3|maser"),
        ("2009ApJ...692..154M", r"maser|v\s*=\s*0|ν\s*=\s*0"),
        ("1983ApJ...264L..65D", r"maser|30\s*SiO|29\s*SiO"),
        ("2004MNRAS.355.1348M", r"1\.6.*10|abundance|04553"),
        ("2006ApJS..165..360K", r"VY CMa|marginally|Table"),
        ("2009ApJ...695.1604Z", r"SO2|Na.*37.*Cl|contaminat"),
        ("2010A&A...510A..80P", r"161\.35|HCN|HNC"),
        ("2016A&A...592A..76D", r"SiS|TiO2|blended"),
        ("2017AJ....154..186K", r"SiO|CS|bandhead|not clearly"),
        ("2004ApJ...607..460L", r"H2S|3\.5.*10|0\.022"),
    ]:
        search_paper(bib, pat, max_hits=5)


if __name__ == "__main__":
    main()
