#!/usr/bin/env python3
"""Targeted paper-text lookups for remaining quote confirmations across Categories B, C, E, F, G, H."""
import re
from common import ROOT

TEXT_DIR = ROOT / "corpus" / "text"


def get_pages(bib: str) -> dict[int, str]:
    for ext in (".md", ".layout.txt", ".txt"):
        p = TEXT_DIR / f"{bib}{ext}"
        if p.exists():
            txt = p.read_text(errors="replace")
            parts = re.split(r"\n?=== PAGE (\d+) ===\n?", txt)
            return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return {}


def clean_line(s: str) -> str:
    return "".join(ch if ch >= " " or ch in "\t" else " " for ch in s).strip()


def search_paper(bib: str, pattern: str, max_hits: int = 5):
    pages = get_pages(bib)
    rx = re.compile(pattern, re.I)
    hits = 0
    for pno, ptxt in sorted(pages.items()):
        for line in ptxt.splitlines():
            cl = clean_line(line)
            if rx.search(cl):
                print(f"  [{bib} p.{pno}] {cl[:240]}")
                hits += 1
                if hits >= max_hits:
                    return


def main():
    queries = [
        ("H_1989_NMLCyg_dist", "1989A&A...210..225N", r"NML\s*Cyg.*\|.*\|.*\|.*|10420.*\|.*|3\.4|3400|2\.0|1\.8"),
        ("F_1988_HD269599s", "1988ApJ...334..639M", r"269599|269858|Shore"),
        ("F_1996_WR_Be", "1996ApJ...470..597M", r"1191|11798|72754|Ofpe|WN9"),
        ("F_2018_M33_classes", "2018MNRAS.480.3706K", r"013406|013235|B416.*iron|Table 5"),
        ("F_1978_OH_HII", "1978AJ.....83...32D", r"31\.1|32\.8|43\.8|if stellar"),
        ("E_2022_NMLCyg_NO_SiO", "2022AJ....164..230S", r"\bNO\b.*not|v\s*=\s*2.*maser|29SiO.*v\s*=\s*2|30SiO.*v\s*=\s*2"),
        ("E_2024_Decin_SiO_v3", "2024A&A...681A..17D", r"SiO.*v\s*=\s*3|maser"),
        ("G_2001_HD89358", "2001ApJ...563..875M", r"HCN|HCO|HNC|first.*molecular|Table 2"),
        ("G_1988_VYCMa_HCN", "1988ApJ...330..374N", r"VY\s*CMa.*HCN|first.*VY|supergiant"),
        ("C_1988_McGregor_JHK", "1988ApJ...324.1071M", r"FIGS|CIGS|1\.6\s*[µμuipf]m|H\s+and\s+K\s+window"),
        ("C_2001_Humphreys_LWS", "2001ApJ...557..844H", r"LWS.*line|Barlow.*H2O|CO.*LWS"),
        ("C_2005_Nielsen_E230M", "2005ApJS..157..138N", r"H2\s|molecular|Lyman"),
        ("C_2014_Montarges_MRH", "2014A&A...572A..17M", r"MR_H|Medium-H|1\.65|H band"),
        ("C_2016_Kraus_CASLEO", "2016A&A...593A.112K", r"CASLEO|REOSC|TiO.*optical|615"),
        ("C_2017_Wittkowski_MRK21", "2017A&A...597A...9W", r"Medium-K-2\.1|2\.1\s*[µμu]m|water.*2\.0|H2O"),
        ("C_2018_Carpenter_STIS", "2018ApJ...869..157C", r"CO\s+A-X|OH\b|H2\b|molecular"),
        ("C_2019_Kaminski_B6", "2019A&A...627A.114K", r"220\.6|Band 6.*line|spectral line.*Band 6|TiO.*Band 6"),
        ("B_1986_Wallerstein_45000", "1986A&A...164..101W", r"4500|incompletely|5000.*8000"),
    ]
    for label, bib, pat in queries:
        print(f"=== {label} ===")
        search_paper(bib, pat, max_hits=5)


if __name__ == "__main__":
    main()
