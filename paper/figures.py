"""Figures for the atlas paper, drawn from the generated site data (site/data/atlas.js).

Not part of the site. The counts come from the pipeline's per-year records (`method.years`, written by
build_site.py from gate.py and the extractions), summed over the years, and are checked to balance before
anything is drawn. Data plots use paper/bordiu.mplstyle (thin frame, inward ticks, Computer Modern);
the PRISMA flow is drawn in the style of the site's Method page (WEB, WEB_RC).

Usage:
    python paper/figures.py            # writes paper/figures/*.pdf
"""

import json
import re
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "paper" / "figures"
STYLE = ROOT / "paper" / "bordiu.mplstyle"

# Exclusion codes at full text, in the paper's wording (docs/protocol.md has the full definitions)
REASONS = {
    "EX-NOMOL": "no molecular observations",
    "EX-CITED": "molecules only cited from other works",
    "EX-PHOT": "photospheric molecular bands only",
    "EX-ISM": "interstellar or foreground gas",
    "EX-TARGET": "not an evolved massive star",
    "EX-THEORY": "models or laboratory work only",
    "EX-TYPE": "not a research article",
}


def load_atlas() -> dict:
    text = (ROOT / "site" / "data" / "atlas.js").read_text()
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


def flow_counts(atlas: dict) -> dict:
    """The PRISMA counts, summed over the search years; stops if a stage does not balance."""
    years = atlas["method"]["years"]
    open_years = [y["year"] for y in years if not y["done"]]
    if open_years:
        raise SystemExit(f"figures: years still open ({open_years}); the flow would not be final")
    s = lambda key: sum(y.get(key) or 0 for y in years)
    c = {
        "first": min(y["year"] for y in years), "last": max(y["year"] for y in years),
        "hits": s("hits"), "either": s("either"), "joint": s("joint"), "sampled": s("sampled"),
        "dropped": s("dropped"), "kept_out": s("kept_out"), "confirmed": s("confirmed"),
        "joint_overturned": s("confirmed_joint"), "no_fulltext": sum(y["outcomes"]["no_fulltext"] for y in years),
        "excluded": sum(y["outcomes"]["excluded"] for y in years), "included": sum(y["outcomes"]["included"] for y in years),
        "stars": sum(1 for st in atlas["stars"] if st.get("status") == "curated"), "records": len(atlas["records"]),
        "reasons": {},
    }
    for y in years:
        for code, n in (y.get("fulltext_codes") or {}).items():
            c["reasons"][code] = c["reasons"].get(code, 0) + n
    checks = {
        "screened = passed + joint": c["hits"] == c["either"] + c["joint"],
        "passed = kept + dropped + kept out": c["either"] == c["confirmed"] - c["joint_overturned"] + c["dropped"] + c["kept_out"],
        "full text = no text + excluded + included": c["confirmed"] == c["no_fulltext"] + c["excluded"] + c["included"],
        "excluded = sum of reasons": c["excluded"] == sum(c["reasons"].values()),
        "included = papers on the site": c["included"] == len(atlas["papers"]),
    }
    bad = [k for k, ok in checks.items() if not ok]
    if bad:
        raise SystemExit(f"figures: the flow does not balance: {bad}")
    return c


# The site's light theme (site/style.css), for figures drawn in the style of the web page
WEB = {"ink": "#0b0b0b", "ink2": "#52514e", "surface": "#fcfcfb", "surface2": "#f3f2ee", "border": "#e3e3e1",
       "border_out": "#c9c8c2", "accent": "#2a78d6", "accent_wash": "#e8f1fc"}
# Inter stands in for the site's system sans; Type 3 because matplotlib cannot embed its OpenType (CFF) outlines as Type 42
WEB_RC = {"font.family": "sans-serif", "font.sans-serif": ["Inter", "DejaVu Sans"], "text.usetex": False,
          "text.color": WEB["ink"], "pdf.fonttype": 3}


# Two looks for the diagrams. "web": the site's Method page (Inter, site colours). "serif": in between the site and
# the journal style (paper/bordiu.mplstyle): the same layout and large counts, set in Computer Modern through TeX,
# with black frames and arrows and steelblue for the included papers.
LOOKS = {
    "web": {"rc": WEB_RC, "ink": WEB["ink"], "ink2": WEB["ink2"], "main": (WEB["surface"], WEB["border"]),
            "out": (WEB["surface2"], WEB["border_out"]), "in": (WEB["accent_wash"], WEB["accent"]), "accent": WEB["accent"],
            "arrow": WEB["ink2"], "radius": 0.16, "lw": 0.9,
            "bold": lambda t: t, "weight": "semibold", "stage": lambda t: t.upper(), "text": lambda t: t,
            "num": lambda n: f"{n:,}".replace(",", "\u2009")},
    "serif": {"rc": {"font.family": "serif", "text.usetex": True, "text.color": "black", "pdf.fonttype": 42,
                     "text.latex.preamble": r"\usepackage{amsmath}"},
              "ink": "black", "ink2": "#4a4a4a", "main": ("white", "black"), "out": ("white", "#7a7a7a"),
              "in": ("#eef3f8", "steelblue"), "accent": "steelblue", "arrow": "black", "radius": 0.1, "lw": 0.8,
              "bold": lambda t: rf"\textbf{{{t}}}", "weight": "normal", "stage": lambda t: rf"\textsc{{{t.lower()}}}",
              "text": lambda t: t.replace("–", "--"), "num": lambda n: f"{n:,}".replace(",", r"\,")},
}


def use_inter() -> None:
    """Register Inter with matplotlib, which does not find the system's OpenType fonts by itself."""
    from matplotlib import font_manager
    for f in Path("/usr/share/fonts/opentype/inter").glob("Inter-*.otf"):
        font_manager.fontManager.addfont(str(f))


def prisma_flow(atlas: dict, path: Path, look: str = "web") -> None:
    """PRISMA 2020 flow of the search, drawn like the site's Method page: a large count and a label in each box,
    dashed grey boxes for what was excluded, the included papers in the accent colour. Box widths are measured from
    their text, so the layout holds whatever the counts are."""
    c = flow_counts(atlas)
    reasons = sorted(c["reasons"].items(), key=lambda kv: (-kv[1], kv[0]))
    L = LOOKS[look]
    num, tx_ = L["num"], L["text"]
    use_inter()
    with plt.rc_context(L["rc"]):
        fig, ax = plt.subplots(figsize=(11.5, 8.6))
        ax.set_xlim(0, 16)
        ax.set_ylim(0, 10.6)
        ax.axis("off")
        NUM = dict(fontsize=28, fontweight=L["weight"])
        TITLE = lambda size: dict(fontsize=size + 1.5, fontweight=L["weight"])
        NOTE = lambda size: dict(fontsize=size + (0.5 if look == "serif" else 0), color=L["ink2"])
        STAGE = dict(fontsize=10.5 if look == "web" else 12, color=L["ink2"], fontweight="medium" if look == "web" else "normal")
        PAD, GAP, LINE, H = 0.32, 0.38, 0.3, 1.15

        r = {"id": 9.85, "scr": 8.2, "pass": 6.55, "sought": 4.9, "assess": 3.05, "inc": 0.95}
        boxes = [  # (column, centre, height, count, title, notes, kind, note size)
            ("main", r["id"], H, c["hits"], "Records identified", [f"ADS, refereed articles, {c['first']}–{c['last']}"], "main", 10.5),
            ("main", r["scr"], H, c["hits"], "Records screened", ["title and abstract,", "two independent screeners"], "main", 10.5),
            ("main", r["pass"], H, c["either"], "Passed by either screener", ["every one checked by hand"], "main", 10.5),
            ("main", r["sought"], H, c["confirmed"], "Full texts sought", [], "main", 10.5),
            ("main", r["assess"], H, c["confirmed"] - c["no_fulltext"], "Full texts assessed", ["for eligibility"], "main", 10.5),
            ("main", r["inc"], 1.3, c["included"], "Papers in the atlas", [f"{c['stars']} stars, {num(c['records'])} records"], "in", 10.5),
            ("side", r["scr"], H + 0.2, c["joint"], "Excluded by both screeners",
             [f"{c['sampled']} checked by hand,", f"{c['joint_overturned']} overturned and sent to full text"], "out", 10.5),
            ("side", r["pass"], H + 0.2, c["dropped"] + c["kept_out"], "Excluded by hand",
             [f"{c['dropped']} inclusions overturned,", f"{c['kept_out']} kept out by an earlier verdict"], "out", 10.5),
            ("side", r["sought"], H - 0.25, c["no_fulltext"], "No full text retrieved", [], "out", 10.5),
            ("side", r["assess"], 0.8 + LINE * len(reasons), c["excluded"], "Excluded at full text",
             [f"{REASONS.get(k, k)} ({n})" for k, n in reasons], "out", 10),
        ]
        stages = [(r["id"], "Identification"), ((r["scr"] + r["assess"]) / 2, "Screening"), (r["inc"], "Included")]

        renderer = fig.canvas.get_renderer()

        def width(text, **kw):  # in data units
            t = ax.text(0, 0, text, **kw)
            w = t.get_window_extent(renderer).transformed(ax.transData.inverted()).width
            t.remove()
            return w

        bnum = lambda n: L["bold"](num(n))
        n_w = max(width(bnum(b[3]), **NUM) for b in boxes)
        col_w = {col: 2 * PAD + n_w + GAP + max(max([width(L["bold"](tx_(b[4])), **TITLE(b[7]))] + [width(tx_(n), **NOTE(b[7])) for n in b[5]])
                                                 for b in boxes if b[0] == col) for col in ("main", "side")}
        x0 = {"main": max(width(L["stage"](label), **STAGE) for _, label in stages) + 0.45}
        x0["side"] = x0["main"] + col_w["main"] + 0.95

        for col, yc, h, n, title, notes, kind, size in boxes:
            x = x0[col]
            face, edge = L[kind]
            ax.add_patch(FancyBboxPatch((x, yc - h / 2), col_w[col], h, boxstyle=f"round,pad=0,rounding_size={L['radius']}",
                                        clip_on=False, facecolor=face, edgecolor=edge, lw=L["lw"] * (1.4 if kind == "in" else 1),
                                        ls=(0, (4, 3)) if kind == "out" else "-"))
            ax.text(x + PAD + n_w, yc, bnum(n), ha="right", va="center", color=L["accent"] if kind == "in" else L["ink"], **NUM)
            tx, top = x + PAD + n_w + GAP, yc + len(notes) * LINE / 2
            ax.text(tx, top, L["bold"](tx_(title)), ha="left", va="center", **TITLE(size))
            for i, note in enumerate(notes):
                ax.text(tx, top - (i + 1) * LINE, tx_(note), ha="left", va="center", **NOTE(size))

        def arrow(xa, ya, xb, yb):
            ax.annotate("", xy=(xb, yb), xytext=(xa, ya), annotation_clip=False,
                        arrowprops=dict(arrowstyle="-|>", lw=L["lw"] + 0.1, color=L["arrow"], mutation_scale=12, shrinkA=0, shrinkB=0))

        main = [b for b in boxes if b[0] == "main"]
        mid = x0["main"] + col_w["main"] / 2
        for a, b in zip(main, main[1:]):
            arrow(mid, a[1] - a[2] / 2, mid, b[1] + b[2] / 2)
        for b in boxes:
            if b[0] == "side":
                arrow(x0["main"] + col_w["main"], b[1], x0["side"], b[1])
        for y, label in stages:
            ax.text(0, y, L["stage"](label), ha="left", va="center", **STAGE)

        OUT.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, bbox_inches="tight", facecolor="white")
        plt.close(fig)


def species_label(html: str) -> str:
    """The site's species HTML (H<sub>2</sub>O, <sup>13</sup>CO, <i>c</i>-C<sub>3</sub>H<sub>2</sub>) as matplotlib text."""
    out = re.sub(r"<sub>(.*?)</sub>", r"$_{\1}$", html)
    out = re.sub(r"<sup>(.*?)</sup>", r"$^{\1}$", out)
    return re.sub(r"</?i>", "", out).replace("$$", "")


def mix(color: str, f: float) -> tuple:
    """color-mix(in srgb, color f, white): the site's way of shading a count."""
    from matplotlib.colors import to_rgb
    return tuple(f * c + (1 - f) for c in to_rgb(color))


def cooccurrence(atlas: dict, path: Path, look: str = "web", top: int = 16) -> None:
    """Species detected together, as on the site's Visualizations page: for each pair of the species detected toward
    most stars, the stars where both are detected (best status any paper reports for the star); the diagonal is the
    stars where the species is detected. A dot is no star with both detections, not evidence that one excludes the
    other. Isotopologues are left out, as in the site's default."""
    L = LOOKS[look]
    rank = {"detected": 0, "tentative": 1, "not_detected": 2}
    stars = {s["id"] for s in atlas["stars"] if s.get("status") == "curated"}
    best: dict[str, dict[str, str]] = {}
    for r in atlas["records"]:
        if r["star"] not in stars or atlas["species"].get(r["species"], {}).get("isotopologue"):
            continue
        m = best.setdefault(r["species"], {})
        if r["star"] not in m or rank[r["status"]] < rank[m[r["star"]]]:
            m[r["star"]] = r["status"]
    det = {k: {sid for sid, st in m.items() if st == "detected"} for k, m in best.items()}
    species = sorted((k for k in det if det[k]), key=lambda k: (-len(det[k]), k))[:top]
    n = len(species)
    pair = lambda a, b: len(det[a] & det[b])
    vmax = max(1, *(pair(a, b) for i, a in enumerate(species) for b in species[:i]))
    label = lambda k: L["text"](species_label(atlas["species"][k].get("html") or k))

    rc = {**L["rc"], "mathtext.default": "regular"}
    use_inter()
    with plt.rc_context(rc):
        fig, ax = plt.subplots(figsize=(9.2, 8.6))
        ax.set_xlim(-0.5, n - 0.5)
        ax.set_ylim(n - 0.5, -0.5)
        ax.set_aspect("equal")
        ax.axis("off")
        g = 0.07  # gap between cells
        cell = dict(boxstyle=f"round,pad=0,rounding_size={0.12 if look == 'web' else 0.0}", clip_on=False)
        for i, a in enumerate(species):
            ax.text(-0.75, i, label(a), ha="right", va="center", fontsize=12)
            ax.text(i, -0.8, label(a), ha="center", va="bottom", fontsize=12, rotation=90 if look == "serif" else 60,
                    rotation_mode="anchor" if look == "web" else "default")
            for j, b in enumerate(species[: i + 1]):
                if i == j:
                    face, txt, color = ("#f3f2ee" if look == "web" else "#ececec"), L["bold"](str(len(det[a]))), L["ink"]
                else:
                    k = pair(a, b)
                    f = k / vmax
                    face = mix(L["accent"], 0.10 + 0.65 * f) if k else "white"
                    txt = str(k) if k else "·"
                    color = "white" if f > 0.55 else (L["ink"] if k else "#9a9a9a")
                ax.add_patch(FancyBboxPatch((j - 0.5 + g / 2, i - 0.5 + g / 2), 1 - g, 1 - g, facecolor=face,
                                            edgecolor=L["main"][1] if look == "web" else "#bdbdbd", lw=0.5, **cell))
                ax.text(j, i, txt, ha="center", va="center", fontsize=11.5, color=color,
                        fontweight=L["weight"] if i == j else "normal")
        OUT.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, bbox_inches="tight", facecolor="white")
        plt.close(fig)


def main() -> None:
    plt.style.use(STYLE)
    if shutil.which("latex"):  # true Computer Modern when TeX is installed; mathtext CM otherwise
        plt.rcParams.update({"text.usetex": True, "text.latex.preamble": r"\usepackage{amsmath}"})
    atlas = load_atlas()
    prisma_flow(atlas, OUT / "prisma_flow.pdf")
    prisma_flow(atlas, OUT / "prisma_flow_serif.pdf", look="serif")
    cooccurrence(atlas, OUT / "cooccurrence.pdf")
    cooccurrence(atlas, OUT / "cooccurrence_serif.pdf", look="serif")
    print(f"figures: {', '.join(sorted(f.name for f in OUT.glob('*.pdf')))} in {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
