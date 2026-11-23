# Classes for the 44 unclassified stars (2026-11-23)

44 of the atlas's 252 stars show the generic class "Evolved massive star": no `type`
override, no cited spectral type with a class, and a SIMBAD object type that `promote.py`
does not map (`*`, `LP*`, `Mi*`, `Y*O`, `PN`, …). This table gives, for each, the class
its paper states, with a quote from the local full text (`corpus/text/`, or the scan where
the OCR lost it), a suggestion, and cbordiu's verdict (2026-11-23: every suggestion
accepted; of the alternatives, drop rows 35 and 37–39 and 41, keep row 40 unclassified).
Each accepted class is a `type` override in `pipeline/star_overrides.json`, keyed by the
name as written, with the quote as its reason; each drop is a `drop` override (new in
`promote.py`), which removes the star and its records from the atlas while the paper stays
included for its other targets. After `promote.py`: 247 stars, 4 unclassified (row 40 and
the deferred rows 42–44), 15 red supergiant candidates.

Suggestions: a class from the list the site already uses, **RSG cand.** (= `Red
supergiant candidate`), **drop** (not an evolved massive star by the paper's own account;
removed from the atlas with the reason recorded), or **defer**.

## A. 2012A&A...541A..36V (SiO masers in RSG clusters): 22 stars

Every star of this paper is in Table 2 ("SiO v = 1; J = 2 - 1 detections toward red
supergiants") or Table 3 ("Red Supergiants without SiO v = 1; J = 2 - 1 detection"),
grouped by the cluster paper that classified it. The suggestion follows the group.

| # | Star (atlas id) | Name in paper | SIMBAD | Group and quote | Suggestion | Verdict |
|---|---|---|---|---|---|---|
| 1–9 | 2mass-j18075072-2004092, -j18083734-1950053, -j18093749-1928271, -j18145309-1700513, -j18163818-1623339, -j18165596-1609543, -j18180530-1557193, -j18251119-1228401, -j18273907-1139230 | CTC2004 64, 70, 74, 97, 121, 125, 152, 184, 194 | `*`; 125 and 194 `LP?` | Comerón et al. 2004, Sect. 6.11: "Comerón et al. (2004) identified 18 RSGs located in the Inner Galaxy. We observed nine of these RSGs, but maser emission was not detected." | Red supergiant | accepted |
| 10–14 | bsd96-1, bsd96-14, bsd96-79, gcirs-22 (BSD96 48), gcirs-18 (BSD96 109) | BSD96 1, 14, 48, 79, 109 | `*` | Blum et al. 2003, Galactic center, Sect. 6.11: "We observed 7 out of the 17 RSGs listed by Blum et al. (2003), but no maser lines were detected." | Red supergiant | accepted |
| 15 | 2mass-j18380129-0652519 | FMR2006 16 | `*` | RSGC1, Sect. 6.1: "Figer et al. (2006) reported on a cluster containing 14 RSGs […] High-resolution near-infrared spectroscopy confirmed their memberships" | Red supergiant | accepted |
| 16 | stephenson-2-dfk-1 | Stephenson 2 DFK 1 (also St2-18 in 2010PASJ) | `s?r` | RSGC2, Table 2 (detection); Sect. 6.2: "a total of 26 cluster members are spectroscopically confirmed RSG stars (Davies et al. 2007)". 2010PASJ calls St2-18 "an enigmatic object" (K = 1.03, 30× an average bulge SiO source) but does not question its class. | Red supergiant | accepted |
| 17 | stephenson-2-dfk-10 | Stephenson 2 DFK 10 (also St2-05) | `sg*` | RSGC2, Table 3; 2010PASJ: "Stephenson #2 includes St2-01 up to St2-05" | Red supergiant | accepted |
| 18 | v500-cas | V500Cas | `S*` | Per OB1 (Pierce et al. 2000; Mermilliod et al. 2008), Table 3 | Red supergiant | accepted |
| 19–20 | vlh96-a, vlh96-b | VLH96 A & VLH96 B | `LP?`, `*` | SGR 1900+14 cluster, Sect. 6.8: "the two RSG stars that are members of the stellar cluster associated with the magnetar […] The two M5I stars have an angular separation of just ∼ 2′′" | Red supergiant | accepted |
| 21 | mfd2010-6 | MFD2010 6 | `*` | GLIMPSE9, Sect. 6.7: "We included in our target list all 4 late-type stars detected in the direction of the GLIMPSE9 cluster (3 RSGs and 1 giant)." The paper does not say which of the four is the giant. | RSG cand. (or look up Messineo et al. 2010) | accepted (RSG cand.) |
| 22 | ztf-j184522-53-032226-2 | 2MASS J18452254-0322261 | `LP*` | RSGC3, Sect. 6.3: "Our list includes also 2MASS J18452254-0322261, which is not listed among the stellar members by Clark et al. (2009)." | RSG cand. | accepted (RSG cand.) |

## B. 2010PASJ...62..391D (SiO/H2O masers, Stephenson 2): 2 stars

| # | Star | Name in paper | SIMBAD | Quote | Suggestion | Verdict |
|---|---|---|---|---|---|---|
| 23 | stephenson-2-dfk-4 | St2-15 | `sg*` | "some stars at the northern part of Stephenson #2 (i.e, St2-15, St2-21, St2-23, St2-27, and St2-29), which are located far from the cluster center, are not physically associated with Stephenson #2." | RSG cand. (DFK 4 is an RSG in Davies et al. 2007, but this paper doubts membership) | accepted (RSG cand.) |
| 24 | msx6c-g026-0708-00-0208 | St2-26 | `sg*` | "Stephenson #2 SW includes St2-08, St2-11, St2-14, St218 and St2-26 […] For convenience, we presume that Stephenson #2 SW is associated with Stephenson #2." SiO at 92.3 km/s, the SW group's velocity. | RSG cand. | accepted (RSG cand.) |

## C. 2001A&A...368..950V (masers in the Magellanic Clouds): 5 stars

Table 2: "The SMC & LMC targets, together with their IRAS flux densities (in Jy),
classifications and whether OH 1612 MHz masers are detected", column `type`.

| # | Star | Name in paper | SIMBAD | Quote | Suggestion | Verdict |
|---|---|---|---|---|---|---|
| 25 | woh-s-71 | IRAS04553-6933 | `LP*` | Table 2 `RSG`; Sect. 3.1.2: "This supergiant is of spectral type M2 (WOH S71: Westerlund et al. 1981)." | Red supergiant | accepted |
| 26 | sv-hv-2255 | IRAS04581-7013 | `LP*` | Table 2 `RSG`; Sect. 3.1.4: "This is a variable star (HV2255) of spectral type M4." | Red supergiant | accepted |
| 27 | iras-05346-6949 | IRAS05346-6949 | `LP*` | Table 2 `RSG`; Sect. 3.2.1: "This is thought to be a very luminous and highly obscured RSG (Elias et al. 1986), but this is still uncertain." | RSG cand. (or RSG, as Table 2) | accepted (RSG cand.) |
| 28 | iras-04530-6916 | IRAS04530-6916 | `LP*` | Table 2 `RSG ?`; Sect. 3.1.1: "This source may be interpreted as a luminous RSG or AGB star" | RSG cand. | accepted (RSG cand.) |
| 29 | hd-269404 | IRAS05216-6753 | `PN` | Table 2 `RSG ?`; Sect. 3.1.5: "possibly an earlytype supergiant underlying its CSE (Zijlstra et al. 1996) […] it may be a proto-PN or post-RSG object" | RSG cand., or Post-red supergiant (candidate); unclear | accepted (RSG cand.) |

## D. 2013A&A...558A..17O (SINFONI K-band survey), and B[e] papers: 6 stars

2013 Table 1 ("Literature stellar parameters") has a classification column; it was not
read as a spectral type, so it did not reach `classify.py`.

| # | Star | Name in paper | SIMBAD | Quote | Suggestion | Verdict |
|---|---|---|---|---|---|---|
| 30 | s-dor | LHA 120-S 96 (S Dor), HD 35343 | `sg*` | 2013 Table 1: "LHA 120-S 96 \| S Dor, HD 35343, R88 \| … \| LBV"; text: "The LBVs S Dor and LHA 120-S 128" | LBV | accepted |
| 31 | hd-269662 | LHA 120-S 116 (R110) | `sg*` | 2013 Table 1: "LHA 120-S 116 \| HD 269662, R110 \| … \| LBV" | LBV | accepted |
| 32 | lha-120-s-93 | LHA 120-S 93 | `LP*` | 2013 Table 1: "LHA 120-S 93 \| … \| B9Ib \| B[e]SG" | B[e] supergiant | accepted |
| 33 | wray-15-406 | Hen 3-298 | `s?b` | 2013 Table 1: "Hen 3-298 \| … \| < B3 \| B[e]SG"; 2005A&A title "Properties of galactic B[e] supergiants. IV. Hen3-298 and Hen3-303." | B[e] supergiant | accepted |
| 34 | hd-87643 | HD 87643 | `Or*` | 2026ApJ..1005L..34B: "it is a B3I star (S. N. Shore et al. 1990)"; 2018MNRAS title "Resolving the kinematics of the disks around Galactic B[e] supergiants" | B[e] supergiant | accepted |
| 35 | wray-15-413 | Hen3-303 | `LP?` | 2005A&A abstract: "Hen3-303 seems to be a less luminous B-type object (logL/L⊙ ∼4.3)"; conclusions place both in "B[e]WD" (B[e] with warm dust), not as a supergiant. | B[e] star (or drop: log L 4.3 is below the supergiant range) | **drop** |

## E. Single papers: 6 stars

| # | Star | Paper | SIMBAD | Quote | Suggestion | Verdict |
|---|---|---|---|---|---|---|
| 36 | tw-peg | 1977A&A....54..593B | `AB*` | Table 1 "OH survey of M supergiants", TW Peg: "M6-7I, SR" (read on the scan; the OCR text lost the cell) | RSG cand., same situation as the 7 RSG candidates (paper: supergiant; SIMBAD: AGB) | accepted (RSG cand.) |
| 37 | case-181 | 2019ApJ...876..116Q (IRC+10401) | `C*` | "while IRC+10401 might be an AGB star, AFGL 2233 could be an RSG star"; "log(L/L⊙)=4.1 for IRC +10401 […] can be associated both with AGB stars and RSG objects" | RSG cand., or drop as AGB; the paper leans AGB | **drop** |
| 38 | iras-00483-7347 | 2008A&A...487.1055V | `Mi*` | Table 2 "dust-enshrouded oxygen-rich AGB stars and red supergiants" (M8), no individual class; 2001A&A...368..950V Table 2 lists it as `AGB` | drop (AGB), or RSG cand. | **drop** |
| 39 | bi-cru | 1988ApJ...324.1071M | `Sy*` | Appendix: "suggest that BI Cru may be a symbiotic star […] If BI Cru is a Bep star of relatively high excitation, TiO absorption may have appeared during the ejection of a shell" | Emission-line star (the paper leaves it open), or drop as symbiotic | **drop** |
| 40 | iras-19312+1950 | 2015PASJ...67...95N, 2016ApJ...825...16N | `Y*O` | 2015: three hypotheses, "(1) a red nova formed by the merger of two main sequence stars […], (2) a mass-losing evolved star physically associated with a small, isolated molecular cloud, and (3) a mass-losing evolved star behind a smal[l cloud]"; maser properties "consistent with those of AGB/post-AGB stars or RSGs" | keep unclassified, or drop (nature unknown; not shown to be massive) | keep unclassified (nature unknown) |
| 41 | v4332-sgr | 2005PASJ...57L..25D | `CV*` | "the same type of eruptive variable [as V838 Mon], V4332 Sgr"; "two examples of the eruptive formation of an M supergiant in the Galaxy: V838 Mon and V4332 Sgr" | Luminous red nova remnant (as V838 Mon's override); possibly drop, since its progenitor is thought to be low-mass | **drop** |

## F. Deferred by cbordiu (2026-11-23)

| # | Star | Paper | Note |
|---|---|---|---|
| 42–44 | oh-31-1-0-2, oh-32-8-0-3, oh-43-8-0-1 | 1978AJ.....83...32D | Unresolved in SIMBAD; may be out of scope ("if stellar"; OH 43.8-0.1 may be an H II region). Left for now. |

## Not in this table

The 7 existing `Red supergiant candidate` overrides (GL 2103, GL 2999, GM103, Mc8-03,
Mc8-05, Mc13-5, Mc13-6; `TODO.md`) need checks against later work, which the local full
texts cannot give. Rows 21–24, 27–29 and 36–38 above would join them if accepted as
candidates.
