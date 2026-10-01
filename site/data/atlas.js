window.ATLAS = {
 "generated": "2026-10-01T07:47:03+00:00",
 "corpus_query": "Query version 2 (docs/protocol.md, version 2 (2026-09-30)), run once per publication year.\nQ1: collection:astronomy doctype:article property:refereed year:Y abs:(\"luminous blue variable\" OR LBV OR \"yellow hypergiant\" OR hypergiant OR \"yellow supergiant\" OR \"post-red supergiant\" OR \"red supergiant\" OR RSG OR \"B[e] supergiant\" OR \"B[e] star\" OR \"sgB[e]\" OR \"Wolf-Rayet\" OR \"WR star\" OR \"WR nebula\" OR \"ring nebula\" OR \"evolved massive star\" OR \"massive evolved star\") abs:(molecul* OR \"CO\" OR \"carbon monoxide\" OR SiO OR HCN OR HNC OR \"HCO+\" OR \"N2H+\" OR NH3 OR ammonia OR H2O OR water OR \"SO\" OR SO2 OR \"CN\" OR \"H2\" OR TiO OR AlO OR chemistry OR bandhead OR \"band head\")",
 "stars": [
  {
   "id": "ah-sco",
   "status": "curated",
   "names_seen": [
    "AH Sco"
   ],
   "found_in": [
    "2024A&A...681A..50W",
    "2024A&A...683A..19G"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* AH Sco",
   "resolved_by": "AH Sco",
   "name": "AH Sco",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "17 11 17.01",
   "dec": "-32 19 30.7",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20AH%20Sco",
   "aliases": [
    "2MASS J17111702-3219308",
    "AAVSO 1704-32",
    "AN 223.1907",
    "CD-32 12429",
    "CPC 17 9041",
    "CPD-32 4382",
    "GEN# +1.00155161",
    "GSC 07365-00527",
    "Gaia DR2 5979926504430920192",
    "Gaia DR3 5979926504430920192",
    "HD 155161",
    "HIC 84071",
    "HIP 84071",
    "IRAS 17080-3215",
    "IRC -30282"
   ],
   "ascii": "AH Sco",
   "params": [
    {
     "target": "AH Sco",
     "param": "teff",
     "value": "3700",
     "unit": "K",
     "limit": "none",
     "numeric": 3700,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "3700"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "radius",
     "value": "9.8E+13",
     "unit": "cm",
     "limit": "none",
     "numeric": 98000000000000,
     "origin": "this_paper",
     "cited": "",
     "note": "from angular diameter and distance",
     "audit": {
      "tokens": [
       "9.8"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "mass_loss_rate",
     "value": "1.0E-05",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 1e-05,
     "origin": "adopted",
     "cited": "Jura & Kleinmann (1990)",
     "note": "scaled to new distance",
     "audit": {
      "tokens": [
       "10-05"
      ],
      "in_paper": false
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "expansion_velocity",
     "value": "35.4",
     "unit": "km/s",
     "limit": "none",
     "numeric": 35.4,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "35.4"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "distance",
     "value": "2260",
     "unit": "pc",
     "limit": "none",
     "numeric": 2.26,
     "origin": "adopted",
     "cited": "Chen & Shen (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "2260"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "spectral_type",
     "value": "RSG",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "Stellar type, Table 1",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "mass_loss_rate",
     "value": "8.0E-06",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 8e-06,
     "origin": "adopted",
     "cited": "Jura & Kleinmann (1990)",
     "note": "original literature value at D=2000 pc (Table 3), 60 um empirical formula",
     "audit": {
      "tokens": [
       "8.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "distance",
     "value": "2000",
     "unit": "pc",
     "limit": "none",
     "numeric": 2,
     "origin": "adopted",
     "cited": "Jura & Kleinmann (1990)",
     "note": "old distance assumed in literature mass-loss rate (Table 3)",
     "audit": {
      "tokens": [
       "2000"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "AH Sco",
     "param": "luminosity",
     "value": "5.52",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.52,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "5.52"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "AH Sco",
     "param": "teff",
     "value": "3600",
     "unit": "K",
     "limit": "none",
     "numeric": 3600,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "3600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "AH Sco",
     "param": "current_mass",
     "value": "20",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 20,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "20"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "AH Sco",
     "param": "radius",
     "value": "1411",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1411,
     "origin": "adopted",
     "cited": "",
     "note": "photospheric radius of the model at τRoss = 2/3",
     "audit": {
      "tokens": [
       "1411"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "AH Sco",
     "param": "mass_loss_rate",
     "value": "-4.0 ± 0.50",
     "unit": "log M_sun yr-1",
     "limit": "none",
     "numeric": 0.0001,
     "origin": "this_paper",
     "cited": "",
     "note": "best fit from the MARCS+wind model",
     "audit": {
      "tokens": [
       "4.0",
       "0.50"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "AH Sco",
     "param": "expansion_velocity",
     "value": "25 ± 5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Richards & Yates (1998), van Loon et al. (2005), and Beasor & Davies (2017)",
     "note": "fiducial wind terminal velocity v∞ assumed in the MARCS+wind model for all sources",
     "audit": {
      "tokens": [
       "25",
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    }
   ]
  },
  {
   "id": "alf-ori",
   "status": "curated",
   "names_seen": [
    "Betelgeuse",
    "α Ori"
   ],
   "found_in": [
    "2024A&A...681A..17D",
    "2024MNRAS.527L..88D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "* alf Ori",
   "resolved_by": "α Ori",
   "name": "alf Ori",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "05 55 10.30",
   "dec": "+07 24 25.4",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=%2A%20alf%20Ori",
   "aliases": [
    "58 Ori",
    "alf Ori",
    "H 639A",
    "KAR 1",
    "2MASS J05551028+0724255",
    "AAVSO 0549+07",
    "ADS 4506 AP",
    "AG+07 681",
    "BD+07 1055",
    "CCDM J05552+0724AP",
    "CSI+07 1055 1",
    "EIC 108",
    "FK5 224",
    "GC 7451",
    "GCRV 3679"
   ],
   "ascii": "alf Ori",
   "params": [
    {
     "target": "α Ori",
     "param": "luminosity",
     "value": "4.94",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 4.94,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "4.94"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "teff",
     "value": "3600",
     "unit": "K",
     "limit": "none",
     "numeric": 3600,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "3600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "spectral_type",
     "value": "M2Iab",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "distance",
     "value": "168",
     "unit": "pc",
     "limit": "none",
     "numeric": 0.168,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "168"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "initial_mass",
     "value": "19.5",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 19.5,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "19.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "expansion_velocity",
     "value": "13",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 13,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "13"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "mass_loss_rate",
     "value": "0.4e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 4e-07,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "0.4"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "radius",
     "value": "764",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 764,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "764"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "systemic_velocity",
     "value": "3.4",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 3.4,
     "origin": "this_paper",
     "cited": "",
     "note": "vLSR",
     "audit": {
      "tokens": [
       "3.4"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "α Ori",
     "param": "shell_size",
     "value": "800",
     "unit": "R_star",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "O'Gorman et al. (2012)",
     "note": "CO envelope radius Rout",
     "audit": {
      "tokens": [
       "800"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "Betelgeuse",
     "param": "spectral_type",
     "value": "M2I",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Levesque et al. (2005)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "mass_loss_rate",
     "value": "1.2e-6",
     "unit": "M⊙yr-1",
     "limit": "none",
     "numeric": 1.2e-06,
     "origin": "adopted",
     "cited": "Le Bertre et al. 2012",
     "note": "",
     "audit": {
      "tokens": [
       "1.2"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "current_mass",
     "value": "16.5-19",
     "unit": "M⊙",
     "limit": "range",
     "numeric": 17.75,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "the paper says 'mass estimated between'; it does not say whether this is the initial or current mass",
     "audit": {
      "tokens": [
       "16.5",
       "19"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "distance",
     "value": "168",
     "unit": "pc",
     "limit": "none",
     "numeric": 0.168,
     "origin": "adopted",
     "cited": "Joyce et al. (2020)",
     "note": "+28 -15 pc, seismic analysis",
     "audit": {
      "tokens": [
       "168"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "distance",
     "value": "222",
     "unit": "pc",
     "limit": "none",
     "numeric": 0.222,
     "origin": "adopted",
     "cited": "Harper et al. (2017)",
     "note": "+48 -34 pc, radio astrometry combined with Hipparcos",
     "audit": {
      "tokens": [
       "222"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "teff",
     "value": "3650",
     "unit": "K",
     "limit": "none",
     "numeric": 3650,
     "origin": "adopted",
     "cited": "Levesque et al. 2005",
     "note": "±25 K",
     "audit": {
      "tokens": [
       "3650"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    },
    {
     "target": "Betelgeuse",
     "param": "teff",
     "value": "3690",
     "unit": "K",
     "limit": "none",
     "numeric": 3690,
     "origin": "adopted",
     "cited": "Ohnaka 2014",
     "note": "±54 K",
     "audit": {
      "tokens": [
       "3690"
      ],
      "in_paper": true
     },
     "bibcode": "2024MNRAS.527L..88D"
    }
   ]
  },
  {
   "id": "ba-1-558",
   "status": "curated",
   "names_seen": [
    "J004320.97+414039.6"
   ],
   "found_in": [
    "2025MNRAS.541.4049K"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "BA 1-558",
   "resolved_by": "LGGS J004320.97+414039.6",
   "name": "BA 1-558",
   "otype": "s*b",
   "type": "B[e] supergiant",
   "ra": "00 43 20.94",
   "dec": "+41 40 39.5",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=BA%201-558",
   "aliases": [
    "2MASS J00432093+4140393",
    "BA 1-558",
    "Gaia DR2 381299328160870272",
    "Gaia DR3 381299328160870272",
    "LGGS J004320.97+414039.6",
    "TIC 438259012",
    "[AMB2011] HII 2097",
    "[MLV92] 383221",
    "[PAV78] 644",
    "[WB92a] 114A"
   ],
   "overrides": {
    "J004320.97+414039.6": {
     "type": "B[e] supergiant",
     "reason": "2025MNRAS.541.4049K classifies it as a B[e] supergiant candidate in M31; SIMBAD lists a blue supergiant."
    }
   },
   "ascii": "BA 1-558",
   "params": [
    {
     "target": "J004320.97+414039.6",
     "param": "luminosity",
     "value": "5.01",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.01,
     "origin": "adopted",
     "cited": "Humphreys et al. 2014",
     "note": "",
     "audit": {
      "tokens": [
       "5.01"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004320.97+414039.6",
     "param": "spectral_type",
     "value": "post-RSG B[e]SG",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "new classification",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004320.97+414039.6",
     "param": "initial_mass",
     "value": "20",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 20,
     "origin": "adopted",
     "cited": "Ekström et al. 2012",
     "note": "tracks for a 20 M_sun star said to approximately represent the evolution of the object",
     "audit": {
      "tokens": [
       "20"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    }
   ]
  },
  {
   "id": "ba-1-621",
   "status": "curated",
   "names_seen": [
    "J004415.00+420156.2"
   ],
   "found_in": [
    "2025MNRAS.541.4049K"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "BA 1-621",
   "resolved_by": "LGGS J004415.00+420156.2",
   "name": "BA 1-621",
   "otype": "s*b",
   "type": "Blue supergiant",
   "ra": "00 44 14.98",
   "dec": "+42 01 56.1",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=BA%201-621",
   "aliases": [
    "2MASS J00441499+4201563",
    "AP J00441500+4201562",
    "BA 1-621",
    "Gaia DR3 387314962432997120",
    "LGGS J004415.00+420156.2",
    "MLA 953",
    "TIC 191466413",
    "[AMB2011] HII 2747",
    "[MMD2006] 93",
    "[PAV78] 843"
   ],
   "ascii": "BA 1-621",
   "params": [
    {
     "target": "J004415.00+420156.2",
     "param": "luminosity",
     "value": "5.73",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.73,
     "origin": "adopted",
     "cited": "Humphreys et al. 2014",
     "note": "",
     "audit": {
      "tokens": [
       "5.73"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004415.00+420156.2",
     "param": "spectral_type",
     "value": "B[e]SG",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "new classification",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    }
   ]
  },
  {
   "id": "ck-car",
   "status": "curated",
   "names_seen": [
    "CK Car"
   ],
   "found_in": [
    "2024A&A...683A..19G"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* CK Car",
   "resolved_by": "CK Car",
   "name": "CK Car",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "10 24 25.35",
   "dec": "-60 11 29.0",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20CK%20Car",
   "aliases": [
    "2MASS J10242536-6011289",
    "AAVSO 1020-59",
    "CD-59 3058",
    "CPC 20 2972",
    "CPD-59 2101",
    "GC 14303",
    "GCRV 27232",
    "GSC 08956-01865",
    "Gaia DR1 5254827443673628288",
    "Gaia DR2 5254827443673628288",
    "Gaia DR3 5254827443673628288",
    "HD 90382",
    "IRAS 10226-5956",
    "LLNS 1082",
    "PPM 357970"
   ],
   "ascii": "CK Car",
   "params": [
    {
     "target": "CK Car",
     "param": "luminosity",
     "value": "4.86",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 4.86,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "4.86"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "CK Car",
     "param": "teff",
     "value": "3500",
     "unit": "K",
     "limit": "none",
     "numeric": 3500,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "3500"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "CK Car",
     "param": "current_mass",
     "value": "15",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 15,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "15"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "CK Car",
     "param": "radius",
     "value": "690",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 690,
     "origin": "adopted",
     "cited": "",
     "note": "photospheric radius of the model at τRoss = 2/3",
     "audit": {
      "tokens": [
       "690"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "CK Car",
     "param": "mass_loss_rate",
     "value": "-5.0 ± 0.50",
     "unit": "log M_sun yr-1",
     "limit": "none",
     "numeric": 1e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "best fit from the MARCS+wind model",
     "audit": {
      "tokens": [
       "5.0",
       "0.50"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "CK Car",
     "param": "expansion_velocity",
     "value": "25 ± 5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Richards & Yates (1998), van Loon et al. (2005), and Beasor & Davies (2017)",
     "note": "fiducial wind terminal velocity v∞ assumed in the MARCS+wind model for all sources",
     "audit": {
      "tokens": [
       "25",
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    }
   ]
  },
  {
   "id": "f01",
   "status": "curated",
   "names_seen": [
    "F01"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F01",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F01",
   "params": [
    {
     "target": "F01",
     "param": "luminosity",
     "value": "5.42",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.42,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "5.42"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "teff",
     "value": "3450",
     "unit": "K",
     "limit": "none",
     "numeric": 3450,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "3450"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "spectral_type",
     "value": "M5",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "radius",
     "value": "1450",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1450,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "1450"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "systemic_velocity",
     "value": "117.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 117.5,
     "origin": "this_paper",
     "cited": "",
     "note": "vLSR from ALMA CO(2-1)",
     "audit": {
      "tokens": [
       "117.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "expansion_velocity",
     "value": "8",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 8,
     "origin": "this_paper",
     "cited": "",
     "note": "terminal velocity",
     "audit": {
      "tokens": [
       "8"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "mass_loss_rate",
     "value": "2.0e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 2e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "from CO(2-1)",
     "audit": {
      "tokens": [
       "2.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "distance",
     "value": "6600",
     "unit": "pc",
     "limit": "none",
     "numeric": 6.6,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 distance",
     "audit": {
      "tokens": [
       "6600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Davies et al. 2008; Beasor et al. 2020",
     "note": "cluster RSGs",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "luminosity",
     "value": "5.58",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.58,
     "origin": "adopted",
     "cited": "Beasor et al. (2020)",
     "note": "updated luminosity, alternative to Davies et al. 2008",
     "audit": {
      "tokens": [
       "5.58"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "mass_loss_rate",
     "value": "5.57e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 5.57e-06,
     "origin": "adopted",
     "cited": "Beasor et al. (2020)",
     "note": "SED-based Ṁ_SED",
     "audit": {
      "tokens": [
       "5.57"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "age",
     "value": "12",
     "unit": "Myr",
     "limit": "none",
     "numeric": 12,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 cluster age",
     "audit": {
      "tokens": [
       "12"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F01",
     "param": "shell_size",
     "value": "350",
     "unit": "R_star",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "CO envelope radius",
     "audit": {
      "tokens": [
       "350"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "f02",
   "status": "curated",
   "names_seen": [
    "F02"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F02",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F02",
   "params": [
    {
     "target": "F02",
     "param": "luminosity",
     "value": "5.56",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.56,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "5.56"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "teff",
     "value": "3660",
     "unit": "K",
     "limit": "none",
     "numeric": 3660,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "3660"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "spectral_type",
     "value": "M2",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "radius",
     "value": "1500",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1500,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "1500"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "systemic_velocity",
     "value": "120.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 120.5,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "120.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "expansion_velocity",
     "value": "10",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 10,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "10"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "mass_loss_rate",
     "value": "1.8e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 1.8e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "1.8"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "mass_loss_rate",
     "value": "5.18e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 5.18e-06,
     "origin": "adopted",
     "cited": "Beasor et al. (2020)",
     "note": "SED-based Ṁ_SED",
     "audit": {
      "tokens": [
       "5.18"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "distance",
     "value": "6600",
     "unit": "pc",
     "limit": "none",
     "numeric": 6.6,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 distance",
     "audit": {
      "tokens": [
       "6600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Davies et al. 2008; Beasor et al. 2020",
     "note": "cluster RSGs",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "age",
     "value": "12",
     "unit": "Myr",
     "limit": "none",
     "numeric": 12,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 cluster age",
     "audit": {
      "tokens": [
       "12"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F02",
     "param": "shell_size",
     "value": "400",
     "unit": "R_star",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "CO envelope radius",
     "audit": {
      "tokens": [
       "400"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "f03",
   "status": "curated",
   "names_seen": [
    "F03"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F03",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F03",
   "params": [
    {
     "target": "F03",
     "param": "luminosity",
     "value": "5.24",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.24,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "5.24"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "teff",
     "value": "3450",
     "unit": "K",
     "limit": "none",
     "numeric": 3450,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "3450"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "spectral_type",
     "value": "M5",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "radius",
     "value": "1200",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1200,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "1200"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "systemic_velocity",
     "value": "123.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 123.5,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "123.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "expansion_velocity",
     "value": "13",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 13,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "13"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "mass_loss_rate",
     "value": "3.2e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 3.2e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "3.2"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "luminosity",
     "value": "5.33",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.33,
     "origin": "adopted",
     "cited": "Beasor et al. (2020)",
     "note": "updated luminosity, alternative to Davies et al. 2008",
     "audit": {
      "tokens": [
       "5.33"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "mass_loss_rate",
     "value": "4.18e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 4.18e-06,
     "origin": "adopted",
     "cited": "Beasor et al. (2020)",
     "note": "SED-based Ṁ_SED",
     "audit": {
      "tokens": [
       "4.18"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "distance",
     "value": "6600",
     "unit": "pc",
     "limit": "none",
     "numeric": 6.6,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 distance",
     "audit": {
      "tokens": [
       "6600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Davies et al. 2008; Beasor et al. 2020",
     "note": "cluster RSGs",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "age",
     "value": "12",
     "unit": "Myr",
     "limit": "none",
     "numeric": 12,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 cluster age",
     "audit": {
      "tokens": [
       "12"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F03",
     "param": "shell_size",
     "value": "600",
     "unit": "R_star",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "CO envelope radius",
     "audit": {
      "tokens": [
       "600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "f04",
   "status": "curated",
   "names_seen": [
    "F04"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F04",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F04",
   "params": [
    {
     "target": "F04",
     "param": "luminosity",
     "value": "5.32",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.32,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "5.32"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "teff",
     "value": "3752",
     "unit": "K",
     "limit": "none",
     "numeric": 3752,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "3752"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "spectral_type",
     "value": "M1",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "radius",
     "value": "1100",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1100,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "1100"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "systemic_velocity",
     "value": "123.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 123.5,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "123.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "expansion_velocity",
     "value": "15",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 15,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "15"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "mass_loss_rate",
     "value": "4.0e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 4e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "4.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "distance",
     "value": "6600",
     "unit": "pc",
     "limit": "none",
     "numeric": 6.6,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 distance",
     "audit": {
      "tokens": [
       "6600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Davies et al. 2008; Beasor et al. 2020",
     "note": "cluster RSGs",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "age",
     "value": "12",
     "unit": "Myr",
     "limit": "none",
     "numeric": 12,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 cluster age",
     "audit": {
      "tokens": [
       "12"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F04",
     "param": "shell_size",
     "value": "600",
     "unit": "R_star",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "CO envelope radius",
     "audit": {
      "tokens": [
       "600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "f05",
   "status": "curated",
   "names_seen": [
    "F05"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F05",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F05",
   "params": []
  },
  {
   "id": "f06",
   "status": "curated",
   "names_seen": [
    "F06"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F06",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F06",
   "params": []
  },
  {
   "id": "f07",
   "status": "curated",
   "names_seen": [
    "F07"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F07",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F07",
   "params": []
  },
  {
   "id": "f08",
   "status": "curated",
   "names_seen": [
    "F08"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F08",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F08",
   "params": []
  },
  {
   "id": "f09",
   "status": "curated",
   "names_seen": [
    "F09"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F09",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F09",
   "params": []
  },
  {
   "id": "f10",
   "status": "curated",
   "names_seen": [
    "F10"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F10",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F10",
   "params": []
  },
  {
   "id": "f11",
   "status": "curated",
   "names_seen": [
    "F11"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F11",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F11",
   "params": []
  },
  {
   "id": "f12",
   "status": "curated",
   "names_seen": [
    "F12"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F12",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F12",
   "params": []
  },
  {
   "id": "f13",
   "status": "curated",
   "names_seen": [
    "F13"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F13",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F13",
   "params": [
    {
     "target": "F13",
     "param": "luminosity",
     "value": "5.45",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.45,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "5.45"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "teff",
     "value": "3590",
     "unit": "K",
     "limit": "none",
     "numeric": 3590,
     "origin": "adopted",
     "cited": "Messineo et al. (2021)",
     "note": "",
     "audit": {
      "tokens": [
       "3590"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "spectral_type",
     "value": "M3",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Messineo et al. (2021)",
     "note": "classified K2 by Davies et al. 2008",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "radius",
     "value": "1430",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1430,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "1430"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "systemic_velocity",
     "value": "123.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 123.5,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "123.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "expansion_velocity",
     "value": "22",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 22,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "22"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "mass_loss_rate",
     "value": "42e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 4.2e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "42"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "distance",
     "value": "6600",
     "unit": "pc",
     "limit": "none",
     "numeric": 6.6,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 distance",
     "audit": {
      "tokens": [
       "6600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Davies et al. 2008; Beasor et al. 2020",
     "note": "cluster RSGs",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "age",
     "value": "12",
     "unit": "Myr",
     "limit": "none",
     "numeric": 12,
     "origin": "adopted",
     "cited": "Davies et al. 2008",
     "note": "RSGC1 cluster age",
     "audit": {
      "tokens": [
       "12"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F13",
     "param": "shell_size",
     "value": "350",
     "unit": "R_star",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "CO envelope radius",
     "audit": {
      "tokens": [
       "350"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "f14",
   "status": "curated",
   "names_seen": [
    "F14"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F14",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F14",
   "params": []
  },
  {
   "id": "f15",
   "status": "curated",
   "names_seen": [
    "F15"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": false,
   "name": "F15",
   "type": "Evolved massive star",
   "aliases": [],
   "ascii": "F15",
   "params": [
    {
     "target": "F15",
     "param": "luminosity",
     "value": "5.36",
     "unit": "log L/L_sun",
     "limit": "approx",
     "numeric": 5.36,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "post-RSG",
     "audit": {
      "tokens": [
       "5.36"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "F15",
     "param": "teff",
     "value": "6850",
     "unit": "K",
     "limit": "approx",
     "numeric": 6850,
     "origin": "adopted",
     "cited": "Davies et al. (2008)",
     "note": "",
     "audit": {
      "tokens": [
       "6850"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "hd-144812",
   "status": "curated",
   "names_seen": [
    "HD 144812",
    "HD144812"
   ],
   "found_in": [
    "2025MNRAS.540L..28K"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "HD 144812",
   "resolved_by": "HD144812",
   "name": "HD 144812",
   "otype": "s*y",
   "type": "Yellow hypergiant",
   "ra": "16 09 59.14",
   "dec": "-48 34 27.9",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=HD%20144812",
   "aliases": [
    "2MASS J16095912-4834279",
    "CD-48 10577",
    "CPC 0 14409",
    "CPD-48 8189",
    "GEN# +1.00144812",
    "GSC 08315-01630",
    "Gaia DR2 5983723702088571392",
    "Gaia DR3 5983723702088571392",
    "HD 144812",
    "HIC 79207",
    "HIP 79207",
    "Hen 3-1147",
    "IRAS 16063-4826",
    "PPM 321437",
    "RAVE J160959.1-483428"
   ],
   "ascii": "HD 144812",
   "params": [
    {
     "target": "HD 144812",
     "param": "spectral_type",
     "value": "F3Iae",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Houk 1978",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.540L..28K"
    },
    {
     "target": "HD 144812",
     "param": "teff",
     "value": "6400",
     "unit": "K",
     "limit": "none",
     "numeric": 6400,
     "origin": "this_paper",
     "cited": "",
     "note": "best-fit MARCS model",
     "audit": {
      "tokens": [
       "6400"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.540L..28K"
    },
    {
     "target": "HD 144812",
     "param": "distance",
     "value": "1336",
     "unit": "pc",
     "limit": "none",
     "numeric": 1.336,
     "origin": "adopted",
     "cited": "Bailer-Jones et al. 2021",
     "note": "Gaia distance; RUWE 1.4, to be taken with caution",
     "audit": {
      "tokens": [
       "1336"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.540L..28K"
    },
    {
     "target": "HD 144812",
     "param": "binarity",
     "value": "proposed binary with a hot, disk-hosting companion",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.540L..28K"
    },
    {
     "target": "HD 144812",
     "param": "spectral_type",
     "value": "mid F-type",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "Lyubimkov et al. 2010",
     "note": "from best-fit 6400 K MARCS model to IGRINS spectra",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.540L..28K"
    }
   ]
  },
  {
   "id": "kw-sgr",
   "status": "curated",
   "names_seen": [
    "KW Sgr"
   ],
   "found_in": [
    "2024A&A...681A..50W",
    "2024A&A...683A..19G"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* KW Sgr",
   "resolved_by": "KW Sgr",
   "name": "KW Sgr",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "17 52 00.72",
   "dec": "-28 01 20.5",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20KW%20Sgr",
   "aliases": [
    "2MASS J17520073-2801205",
    "AAVSO 1745-28",
    "CD-27 12032",
    "GSC 06849-00057",
    "Gaia DR2 4063462206570029312",
    "Gaia DR3 4063462206570029312",
    "HD 316496",
    "HIC 87433",
    "HIP 87433",
    "IRAS 17488-2800",
    "IRC -30326",
    "JP11 309",
    "RAFGL 2017",
    "SV* HV 4477",
    "TIC 131024903"
   ],
   "ascii": "KW Sgr",
   "params": [
    {
     "target": "KW Sgr",
     "param": "spectral_type",
     "value": "M2",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "RSG",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "teff",
     "value": "3700",
     "unit": "K",
     "limit": "none",
     "numeric": 3700,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "3700"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "radius",
     "value": "7.0E+13",
     "unit": "cm",
     "limit": "none",
     "numeric": 70000000000000,
     "origin": "this_paper",
     "cited": "",
     "note": "from angular diameter and distance",
     "audit": {
      "tokens": [
       "7.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "mass_loss_rate",
     "value": "3.6E-06",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 3.6e-06,
     "origin": "adopted",
     "cited": "Mauron & Josselin (2011)",
     "note": "scaled to new distance",
     "audit": {
      "tokens": [
       "3.6"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "expansion_velocity",
     "value": "27.7",
     "unit": "km/s",
     "limit": "none",
     "numeric": 27.7,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "27.7"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "distance",
     "value": "2400",
     "unit": "pc",
     "limit": "none",
     "numeric": 2.4,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013)",
     "note": "",
     "audit": {
      "tokens": [
       "2400"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "mass_loss_rate",
     "value": "5.6E-06",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 5.6e-06,
     "origin": "adopted",
     "cited": "Mauron & Josselin (2011)",
     "note": "original literature value at D=3000 pc (Table 3), 60 um empirical formula",
     "audit": {
      "tokens": [
       "5.6"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "distance",
     "value": "3000",
     "unit": "pc",
     "limit": "none",
     "numeric": 3,
     "origin": "adopted",
     "cited": "Mauron & Josselin (2011)",
     "note": "old distance assumed in literature mass-loss rate (Table 3)",
     "audit": {
      "tokens": [
       "3000"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "KW Sgr",
     "param": "luminosity",
     "value": "5.24",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.24,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "5.24"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "KW Sgr",
     "param": "teff",
     "value": "3700",
     "unit": "K",
     "limit": "none",
     "numeric": 3700,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "3700"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "KW Sgr",
     "param": "current_mass",
     "value": "20",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 20,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "20"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "KW Sgr",
     "param": "radius",
     "value": "1009",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1009,
     "origin": "adopted",
     "cited": "",
     "note": "photospheric radius of the model at τRoss = 2/3",
     "audit": {
      "tokens": [
       "1009"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "KW Sgr",
     "param": "mass_loss_rate",
     "value": "-4.5 ± 0.50",
     "unit": "log M_sun yr-1",
     "limit": "none",
     "numeric": 3.16e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "best fit from the MARCS+wind model",
     "audit": {
      "tokens": [
       "4.5",
       "0.50"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "KW Sgr",
     "param": "expansion_velocity",
     "value": "25 ± 5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Richards & Yates (1998), van Loon et al. (2005), and Beasor & Davies (2017)",
     "note": "fiducial wind terminal velocity v∞ assumed in the MARCS+wind model for all sources",
     "audit": {
      "tokens": [
       "25",
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    }
   ]
  },
  {
   "id": "lggs-j004229-87+410551-8",
   "status": "curated",
   "names_seen": [
    "J004229.87+410551.8"
   ],
   "found_in": [
    "2025MNRAS.541.4049K"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "LGGS J004229.87+410551.8",
   "resolved_by": "LGGS J004229.87+410551.8",
   "name": "LGGS J004229.87+410551.8",
   "otype": "s*b",
   "type": "Blue supergiant",
   "ra": "00 42 29.86",
   "dec": "+41 05 51.7",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=LGGS%20J004229.87%2B410551.8",
   "aliases": [
    "AP J00422987+4105518",
    "LGGS J004229.87+410551.8",
    "M31GC J004230+410551",
    "[PAV78] 360",
    "[V62] 234"
   ],
   "ascii": "LGGS J004229.87+410551.8",
   "params": [
    {
     "target": "J004229.87+410551.8",
     "param": "luminosity",
     "value": "5.2",
     "unit": "log L/L_sun",
     "limit": "approx",
     "numeric": 5.2,
     "origin": "adopted",
     "cited": "Humphreys et al. 2014",
     "note": "",
     "audit": {
      "tokens": [
       "5.2"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004229.87+410551.8",
     "param": "spectral_type",
     "value": "LBV in S Dor cycle?",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    }
   ]
  },
  {
   "id": "mu-cep",
   "status": "curated",
   "names_seen": [
    "µ Cep"
   ],
   "found_in": [
    "2024A&A...681A..17D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "* mu. Cep",
   "resolved_by": "µ Cep",
   "name": "mu. Cep",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "21 43 30.45",
   "dec": "+58 46 48.1",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=%2A%20mu.%20Cep",
   "aliases": [
    "mu. Cep",
    "2MASS J21433045+5846480",
    "AAVSO 2140+58",
    "ADS 15271 A",
    "AG+58 1378",
    "BD+58 2316",
    "CCDM J21435+5847A",
    "CSI+58 2316 1",
    "Cl Trumpler 37 1319",
    "Trumpler 37 MMU 1319",
    "DO 40029",
    "GC 30440",
    "GCRV 13658",
    "GSC 03979-01616",
    "Gaia DR2 2202630001591176064"
   ],
   "ascii": "mu. Cep",
   "params": [
    {
     "target": "µ Cep",
     "param": "luminosity",
     "value": "5.13",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.13,
     "origin": "adopted",
     "cited": "Montargès et al. (2019)",
     "note": "",
     "audit": {
      "tokens": [
       "5.13"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "teff",
     "value": "3551",
     "unit": "K",
     "limit": "none",
     "numeric": 3551,
     "origin": "adopted",
     "cited": "Montargès et al. (2019)",
     "note": "",
     "audit": {
      "tokens": [
       "3551"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "spectral_type",
     "value": "M2Ia",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "distance",
     "value": "790",
     "unit": "pc",
     "limit": "none",
     "numeric": 0.79,
     "origin": "adopted",
     "cited": "Montargès et al. 2021; Davies & Beasor 2020",
     "note": "average",
     "audit": {
      "tokens": [
       "790"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "expansion_velocity",
     "value": "21",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 21,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "21"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "mass_loss_rate",
     "value": "3.0e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 3e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "3.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "radius",
     "value": "974",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 974,
     "origin": "adopted",
     "cited": "Montargès et al. (2019)",
     "note": "",
     "audit": {
      "tokens": [
       "974"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "initial_mass",
     "value": "17.5",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 17.5,
     "origin": "adopted",
     "cited": "Montargès et al. (2019)",
     "note": "range 15-20 M_sun",
     "audit": {
      "tokens": [
       "17.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "systemic_velocity",
     "value": "31",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 31,
     "origin": "this_paper",
     "cited": "",
     "note": "vLSR",
     "audit": {
      "tokens": [
       "31"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "µ Cep",
     "param": "shell_size",
     "value": "600",
     "unit": "R_star",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Montargès et al. (2019)",
     "note": "CO envelope radius Rout",
     "audit": {
      "tokens": [
       "600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    }
   ]
  },
  {
   "id": "nml-cyg",
   "status": "curated",
   "names_seen": [
    "NML Cyg"
   ],
   "found_in": [
    "2025A&A...698A.179D"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "NML Cyg",
   "resolved_by": "NML Cyg",
   "name": "NML Cyg",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "20 46 25.53",
   "dec": "+40 06 59.4",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=NML%20Cyg",
   "aliases": [
    "2MASS J20462554+4006594",
    "AAVSO 2042+39",
    "GEN# +8.07400448",
    "Gaia DR2 2065235853217670656",
    "Gaia DR3 2065235853217670656",
    "IRC +40448",
    "JP11 5547",
    "NML Cyg",
    "OH 080.8-01.9",
    "RAFGL 2650",
    "TIC 66995250",
    "V1489 Cyg",
    "[A70] 78-0-133",
    "[LFO93] 2044+39",
    "[PCC93] 428"
   ],
   "ascii": "NML Cyg",
   "params": [
    {
     "target": "NML Cyg",
     "param": "spectral_type",
     "value": "red supergiant",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "distance",
     "value": "1.6",
     "unit": "kpc",
     "limit": "none",
     "numeric": 1.6,
     "origin": "adopted",
     "cited": "Zhang et al. 2012b",
     "note": "",
     "audit": {
      "tokens": [
       "1.6"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "luminosity",
     "value": "2.7e5",
     "unit": "L_sun",
     "limit": "approx",
     "numeric": 5.43,
     "origin": "adopted",
     "cited": "Zhang et al. 2012b",
     "note": "",
     "audit": {
      "tokens": [
       "2.7"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "teff",
     "value": "2500",
     "unit": "K",
     "limit": "none",
     "numeric": 2500,
     "origin": "adopted",
     "cited": "Zhang et al. 2012b",
     "note": "",
     "audit": {
      "tokens": [
       "2500"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "initial_mass",
     "value": "25",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Zhang et al. 2012b",
     "note": "",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "age",
     "value": "8",
     "unit": "Myr",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Zhang et al. 2012b",
     "note": "for an assumed 25 M_sun initial mass",
     "audit": {
      "tokens": [
       "8"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "mass_loss_rate",
     "value": "5e-4",
     "unit": "M_sun yr-1",
     "limit": "upper",
     "numeric": 0.0005,
     "origin": "adopted",
     "cited": "Gordon et al. 2018",
     "note": "",
     "audit": {
      "tokens": [
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "mass_loss_rate",
     "value": "a few 1e-4",
     "unit": "M_sun yr-1",
     "limit": "approx",
     "numeric": 0.0003,
     "origin": "adopted",
     "cited": "Andrews et al. 2022",
     "note": "average gas mass-loss rate",
     "audit": {
      "tokens": [
       "10-4"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "expansion_velocity",
     "value": "35",
     "unit": "km s-1",
     "limit": "approx",
     "numeric": 35,
     "origin": "this_paper",
     "cited": "",
     "note": "spherical shell out to 1\" from CO PV diagram; outer arcs slower (22 km/s at 7.5\")",
     "audit": {
      "tokens": [
       "35"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "expansion_velocity",
     "value": "60",
     "unit": "km s-1",
     "limit": "approx",
     "numeric": 60,
     "origin": "this_paper",
     "cited": "",
     "note": "possible fast inner-wind component",
     "audit": {
      "tokens": [
       "60"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "shell_size",
     "value": "2.7e17",
     "unit": "cm",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "maximum projected CO(2-1) extent (11.4\", SE)",
     "audit": {
      "tokens": [
       "2.7"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "binarity",
     "value": "hypothetical binary companion proposed to explain arcs",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "shell_mass",
     "value": "2e-3",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 0.002,
     "origin": "this_paper",
     "cited": "",
     "note": "total dust mass of continuum components A and B (dust, not gas)",
     "audit": {
      "tokens": [
       "2"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "expansion_velocity",
     "value": "30",
     "unit": "km s-1",
     "limit": "approx",
     "numeric": 30,
     "origin": "adopted",
     "cited": "Andrews et al. 2022; Singh et al. 2021",
     "note": "previously reported wind velocity; also assumed as typical terminal velocity for timescale estimates",
     "audit": {
      "tokens": [
       "30"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "mass_loss_rate",
     "value": "several 1e-4",
     "unit": "M_sun yr-1",
     "limit": "approx",
     "numeric": 0.0003,
     "origin": "this_paper",
     "cited": "",
     "note": "supported by the detected CO extent (abstract)",
     "audit": {
      "tokens": [
       "10-4"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "radius",
     "value": "40",
     "unit": "mas",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "expected stellar angular diameter at 230 GHz, based on stellar parameters of Zhang et al. (2012b)",
     "audit": {
      "tokens": [
       "40"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    },
    {
     "target": "NML Cyg",
     "param": "shell_size",
     "value": "1.5e17",
     "unit": "cm",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "smallest projected CO(2-1) extent (6.1\", NW)",
     "audit": {
      "tokens": [
       "1.5"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...698A.179D"
    }
   ]
  },
  {
   "id": "rho-cas",
   "status": "curated",
   "names_seen": [
    "ρ Cas"
   ],
   "found_in": [
    "2024ApJ...974..113A"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "* rho Cas",
   "resolved_by": "ρ Cas",
   "name": "rho Cas",
   "otype": "LP*",
   "type": "Evolved massive star",
   "ra": "23 54 23.03",
   "dec": "+57 29 57.7",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=%2A%20rho%20Cas",
   "aliases": [
    "7 Cas",
    "rho Cas",
    "2MASS J23542302+5729578",
    "AAVSO 2349+56",
    "AG+57 1709",
    "AN 67.1901",
    "BD+56 3111",
    "DO 43798",
    "CDS 1510",
    "FK5 899",
    "GC 33160",
    "GCRV 14955",
    "GEN# +1.00224014",
    "GSC 04009-02605",
    "Gaia DR2 1998148532776177664"
   ],
   "ascii": "rho Cas",
   "params": [
    {
     "target": "ρ Cas",
     "param": "radius",
     "value": "564-700",
     "unit": "R_sun",
     "limit": "range",
     "numeric": 632,
     "origin": "this_paper",
     "cited": "",
     "note": "for distance 2.5-3.1 kpc; LDD diameter 2.09±0.02 mas",
     "audit": {
      "tokens": [
       "564",
       "700"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "shell_size",
     "value": "780-970",
     "unit": "R_sun",
     "limit": "range",
     "numeric": 875,
     "origin": "this_paper",
     "cited": "",
     "note": "circumstellar envelope radius (1.45 mas) from CO-band imaging",
     "audit": {
      "tokens": [
       "780",
       "970"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "spectral_type",
     "value": "F8-G2 Ia0",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Klochkova et al. (2014) Sblewski (2022)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "2.5 - 3.1",
     "unit": "kpc",
     "limit": "range",
     "numeric": 2.8,
     "origin": "adopted",
     "cited": "van Genderen et al. (2019) Gorlova et al. (2006)",
     "note": "",
     "audit": {
      "tokens": [
       "2.5",
       "3.1"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "teff",
     "value": "∼ 7000",
     "unit": "K",
     "limit": "approx",
     "numeric": 7000,
     "origin": "adopted",
     "cited": "Kraus et al. (2019) van Genderen et al. (2019)",
     "note": "mean temperature; range 5000-7250 K (Lobel et al. 1998)",
     "audit": {
      "tokens": [
       "7000"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "luminosity",
     "value": "302-530",
     "unit": "L/L_sun × 10^3",
     "limit": "range",
     "numeric": 5.62,
     "origin": "adopted",
     "cited": "van Genderen et al. (2019)",
     "note": "log(L/L_sun) ~5.48-5.72",
     "audit": {
      "tokens": [
       "302",
       "530"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "current_mass",
     "value": "∼ 40",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 40,
     "origin": "adopted",
     "cited": "Gorlova et al. (2006)",
     "note": "",
     "audit": {
      "tokens": [
       "40"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "age",
     "value": "4 - 6",
     "unit": "Myr",
     "limit": "range",
     "numeric": 5,
     "origin": "adopted",
     "cited": "Gorlova et al. (2006)",
     "note": "",
     "audit": {
      "tokens": [
       "4",
       "6"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "mass_loss_rate",
     "value": "5.4e-2",
     "unit": "M_sun yr-1",
     "limit": "upper",
     "numeric": 0.054,
     "origin": "adopted",
     "cited": "Lobel et al. 2003",
     "note": "peak during the 2000-2001 outburst",
     "audit": {
      "tokens": [
       "5.4"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "shell_mass",
     "value": "3e-2",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 0.03,
     "origin": "adopted",
     "cited": "Lobel et al. (2003)",
     "note": "gas shell formed within 200 days after 2000-2001 outburst",
     "audit": {
      "tokens": [
       "3"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "binarity",
     "value": "no companion detected within 50 mas",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "PMOIRED grid search",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "teff",
     "value": "5000 - 7250",
     "unit": "K",
     "limit": "range",
     "numeric": 6125,
     "origin": "adopted",
     "cited": "Lobel et al. (1998)",
     "note": "temperature range, Table 1",
     "audit": {
      "tokens": [
       "5000",
       "7250"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "luminosity",
     "value": "5.48 - 5.72",
     "unit": "log L/L_sun",
     "limit": "range",
     "numeric": 5.6,
     "origin": "adopted",
     "cited": "",
     "note": "stated in text (Sect. 1)",
     "audit": {
      "tokens": [
       "5.48",
       "5.72"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "3.1 ± 0.5",
     "unit": "kpc",
     "limit": "none",
     "numeric": 3.1,
     "origin": "adopted",
     "cited": "Zsoldos & Percy (1991)",
     "note": "from interstellar absorption and absolute visual magnitude",
     "audit": {
      "tokens": [
       "3.1",
       "0.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "2810 +220 -190",
     "unit": "pc",
     "limit": "none",
     "numeric": 2.81,
     "origin": "adopted",
     "cited": "Kusuno et al. (2013)",
     "note": "Cas OB5 membership",
     "audit": {
      "tokens": [
       "2810",
       "220",
       "190"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "2.5±0.3",
     "unit": "kpc",
     "limit": "none",
     "numeric": 2.5,
     "origin": "adopted",
     "cited": "van Genderen et al. (2019)",
     "note": "",
     "audit": {
      "tokens": [
       "2.5",
       "0.3"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "1.1 +0.4 -0.2",
     "unit": "kpc",
     "limit": "none",
     "numeric": 1.1,
     "origin": "adopted",
     "cited": "Bailer-Jones et al. 2018",
     "note": "Gaia DR2; disregarded by the paper",
     "audit": {
      "tokens": [
       "1.1",
       "0.4",
       "0.2"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "distance",
     "value": "6.7 +1.9 -1.6",
     "unit": "kpc",
     "limit": "none",
     "numeric": 6.7,
     "origin": "adopted",
     "cited": "Bailer-Jones et al. 2021",
     "note": "Gaia EDR3; disregarded by the paper",
     "audit": {
      "tokens": [
       "6.7",
       "1.9",
       "1.6"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "radius",
     "value": "2.6±0.3 to 3.3±0.5",
     "unit": "au",
     "limit": "range",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "equivalent to 564-700 R_sun for 2.5-3.1 kpc",
     "audit": {
      "tokens": [
       "2.6",
       "0.3",
       "3.3",
       "0.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    },
    {
     "target": "ρ Cas",
     "param": "radius",
     "value": "450",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 450,
     "origin": "adopted",
     "cited": "Stothers 2012",
     "note": "earlier estimate from luminosity and Teff",
     "audit": {
      "tokens": [
       "450"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...974..113A"
    }
   ]
  },
  {
   "id": "stephenson-2-dfk-52",
   "status": "curated",
   "names_seen": [
    "DFK 52"
   ],
   "found_in": [
    "2025A&A...700L..11S"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "Cl* Stephenson    2    DFK      52",
   "resolved_by": "Cl* Stephenson 2 DFK 52",
   "name": "Stephenson 2 DFK 52",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "18 39 23.41",
   "dec": "-06 02 15.8",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=Cl%2A%20Stephenson%20%20%20%202%20%20%20%20DFK%20%20%20%20%20%2052",
   "aliases": [
    "2MASS J18392341-0602158",
    "Stephenson 2 DFK 52",
    "TIC 328138534"
   ],
   "overrides": {
    "DFK 52": {
     "simbad_query": "Cl* Stephenson 2 DFK 52",
     "reason": "SIMBAD needs the cluster prefix; 2025A&A...700L..11S calls it Stephenson 2 DFK 52."
    }
   },
   "ascii": "Stephenson 2 DFK 52",
   "params": [
    {
     "target": "DFK 52",
     "param": "spectral_type",
     "value": "M0",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Davies et al. 2007",
     "note": "from CO band strength",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "distance",
     "value": "5.8",
     "unit": "kpc",
     "limit": "none",
     "numeric": 5.8,
     "origin": "adopted",
     "cited": "Davies et al. 2007",
     "note": "cluster distance, +1.91 -0.76",
     "audit": {
      "tokens": [
       "5.8"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "luminosity",
     "value": "2e4",
     "unit": "L_sun",
     "limit": "none",
     "numeric": 4.3,
     "origin": "adopted",
     "cited": "Humphreys et al. 2020",
     "note": "",
     "audit": {
      "tokens": [
       "2"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "luminosity",
     "value": "2.4e4",
     "unit": "L_sun",
     "limit": "none",
     "numeric": 4.38,
     "origin": "adopted",
     "cited": "Humphreys et al. 2020",
     "note": "value used in the RT model, Table B.1",
     "audit": {
      "tokens": [
       "2.4"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "teff",
     "value": "3800",
     "unit": "K",
     "limit": "none",
     "numeric": 3800,
     "origin": "adopted",
     "cited": "Humphreys et al. 2020",
     "note": "RT model input",
     "audit": {
      "tokens": [
       "3800"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "systemic_velocity",
     "value": "109",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 109,
     "origin": "this_paper",
     "cited": "",
     "note": "from SiO, ±1.2",
     "audit": {
      "tokens": [
       "109"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "mass_loss_rate",
     "value": "3e-6",
     "unit": "M_sun yr-1",
     "limit": "approx",
     "numeric": 3e-06,
     "origin": "this_paper",
     "cited": "",
     "note": "present-day slow spherical component",
     "audit": {
      "tokens": [
       "3"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "mass_loss_rate",
     "value": "5e-5",
     "unit": "M_sun yr-1",
     "limit": "approx",
     "numeric": 5e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "average for the EDE ejection ~4000 yr ago",
     "audit": {
      "tokens": [
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "expansion_velocity",
     "value": "10",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 10,
     "origin": "this_paper",
     "cited": "",
     "note": "slow central component",
     "audit": {
      "tokens": [
       "10"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "expansion_velocity",
     "value": "27",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 27,
     "origin": "this_paper",
     "cited": "",
     "note": "detached equatorial component",
     "audit": {
      "tokens": [
       "27"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_mass",
     "value": "0.1-1",
     "unit": "M_sun",
     "limit": "range",
     "numeric": 0.55,
     "origin": "this_paper",
     "cited": "",
     "note": "total mass in the extended outflow",
     "audit": {
      "tokens": [
       "0.1",
       "1"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_mass",
     "value": "0.05",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 0.05,
     "origin": "this_paper",
     "cited": "",
     "note": "equatorial component",
     "audit": {
      "tokens": [
       "0.05"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_size",
     "value": "50000",
     "unit": "au",
     "limit": "approx",
     "numeric": 50000,
     "origin": "this_paper",
     "cited": "",
     "note": "radius of the outflow",
     "audit": {
      "tokens": [
       "50000"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "age",
     "value": "4000",
     "unit": "yr",
     "limit": "approx",
     "numeric": 4000,
     "origin": "this_paper",
     "cited": "",
     "note": "age of the equatorial ejection",
     "audit": {
      "tokens": [
       "4000"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "binarity",
     "value": "multiple-star interaction hypothesised",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "suggested, not confirmed",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "mass_loss_rate",
     "value": "> 1e-4",
     "unit": "M_sun yr-1",
     "limit": "lower",
     "numeric": 0.0001,
     "origin": "this_paper",
     "cited": "",
     "note": "dramatic mass-loss event ~4000 yr ago, inferred from CO",
     "audit": {
      "tokens": [
       "10-4"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_mass",
     "value": "0.35",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 0.35,
     "origin": "this_paper",
     "cited": "",
     "note": "cumulative mass in detached high-velocity components from scaled CO RT model",
     "audit": {
      "tokens": [
       "0.35"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_mass",
     "value": "1.3",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 1.3,
     "origin": "this_paper",
     "cited": "",
     "note": "total envelope mass from continuum dust mass 6.6e-3 M_sun and gas-to-dust ratio 200",
     "audit": {
      "tokens": [
       "1.3"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_size",
     "value": "23000",
     "unit": "au",
     "limit": "none",
     "numeric": 23000,
     "origin": "this_paper",
     "cited": "",
     "note": "centre radius of the equatorial density enhancement in the RT model",
     "audit": {
      "tokens": [
       "23000"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    },
    {
     "target": "DFK 52",
     "param": "shell_size",
     "value": "45,000",
     "unit": "au",
     "limit": "none",
     "numeric": 45000,
     "origin": "this_paper",
     "cited": "",
     "note": "radial extent of 12CO J=2-1 structures",
     "audit": {
      "tokens": [
       "45000"
      ],
      "in_paper": true
     },
     "bibcode": "2025A&A...700L..11S"
    }
   ]
  },
  {
   "id": "v460-car",
   "status": "curated",
   "names_seen": [
    "V460 Car"
   ],
   "found_in": [
    "2024A&A...683A..19G"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* V460 Car",
   "resolved_by": "V460 Car",
   "name": "V460 Car",
   "otype": "LP*",
   "type": "Evolved massive star",
   "ra": "07 59 37.54",
   "dec": "-60 35 13.4",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20V460%20Car",
   "aliases": [
    "2MASS J07593754-6035134",
    "CD-60 2005",
    "CPC 20.1 2029",
    "CPD-60 1018",
    "NGC 2516 AR 260",
    "NGC 2516 DAC 64",
    "NGC 2516 EGG B",
    "NGC 2516 MMU 110",
    "GC 10873",
    "GCRV 5339",
    "GEN# +2.25160110",
    "GSC 08911-03387",
    "Gaia DR2 5290818758516639104",
    "Gaia DR3 5290818758516639104",
    "HD 66342"
   ],
   "ascii": "V460 Car",
   "params": [
    {
     "target": "V460 Car",
     "param": "luminosity",
     "value": "4.46",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 4.46,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "4.46"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V460 Car",
     "param": "teff",
     "value": "3600",
     "unit": "K",
     "limit": "none",
     "numeric": 3600,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "3600"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V460 Car",
     "param": "current_mass",
     "value": "15",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 15,
     "origin": "adopted",
     "cited": "Cruzalèbes et al. (2019)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "15"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V460 Car",
     "param": "radius",
     "value": "539",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 539,
     "origin": "adopted",
     "cited": "",
     "note": "photospheric radius of the model at τRoss = 2/3",
     "audit": {
      "tokens": [
       "539"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V460 Car",
     "param": "mass_loss_rate",
     "value": "-6.5 ± 0.50",
     "unit": "log M_sun yr-1",
     "limit": "none",
     "numeric": 3.16e-07,
     "origin": "this_paper",
     "cited": "",
     "note": "best fit from the MARCS+wind model",
     "audit": {
      "tokens": [
       "6.5",
       "0.50"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V460 Car",
     "param": "expansion_velocity",
     "value": "25 ± 5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Richards & Yates (1998), van Loon et al. (2005), and Beasor & Davies (2017)",
     "note": "fiducial wind terminal velocity v∞ assumed in the MARCS+wind model for all sources",
     "audit": {
      "tokens": [
       "25",
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    }
   ]
  },
  {
   "id": "v602-car",
   "status": "curated",
   "names_seen": [
    "V602 Car"
   ],
   "found_in": [
    "2024A&A...683A..19G"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* V602 Car",
   "resolved_by": "V602 Car",
   "name": "V602 Car",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "11 13 29.97",
   "dec": "-60 05 28.8",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20V602%20Car",
   "aliases": [
    "2MASS J11132996-6005288",
    "BM V 260",
    "CD-59 3623",
    "CPD-59 3213",
    "GCRV 26025",
    "GSC 08959-00707",
    "Gaia DR2 5337759383848553984",
    "Gaia DR3 5337759383861931904",
    "HD 97671",
    "IRAS 11113-5949",
    "LLNS 4467",
    "PPM 778373",
    "TIC 467450857",
    "TYC 8959-707-1",
    "UCAC3 60-159611"
   ],
   "ascii": "V602 Car",
   "params": [
    {
     "target": "V602 Car",
     "param": "luminosity",
     "value": "5.1",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.1,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "5.1"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V602 Car",
     "param": "teff",
     "value": "3400",
     "unit": "K",
     "limit": "none",
     "numeric": 3400,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "3400"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V602 Car",
     "param": "current_mass",
     "value": "20",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 20,
     "origin": "adopted",
     "cited": "Arroyo-Torres et al. (2013, 2015)",
     "note": "MARCS model parameter",
     "audit": {
      "tokens": [
       "20"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V602 Car",
     "param": "radius",
     "value": "1015",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 1015,
     "origin": "adopted",
     "cited": "",
     "note": "photospheric radius of the model at τRoss = 2/3",
     "audit": {
      "tokens": [
       "1015"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V602 Car",
     "param": "mass_loss_rate",
     "value": "-5.0 ± 0.50",
     "unit": "log M_sun yr-1",
     "limit": "none",
     "numeric": 1e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "best fit from the MARCS+wind model",
     "audit": {
      "tokens": [
       "5.0",
       "0.50"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    },
    {
     "target": "V602 Car",
     "param": "expansion_velocity",
     "value": "25 ± 5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 25,
     "origin": "adopted",
     "cited": "Richards & Yates (1998), van Loon et al. (2005), and Beasor & Davies (2017)",
     "note": "fiducial wind terminal velocity v∞ assumed in the MARCS+wind model for all sources",
     "audit": {
      "tokens": [
       "25",
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...683A..19G"
    }
   ]
  },
  {
   "id": "vx-sgr",
   "status": "curated",
   "names_seen": [
    "VX Sgr"
   ],
   "found_in": [
    "2024A&A...681A..17D",
    "2024A&A...681A..50W"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* VX Sgr",
   "resolved_by": "VX Sgr",
   "name": "VX Sgr",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "18 08 04.04",
   "dec": "-22 13 26.6",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20VX%20Sgr",
   "aliases": [
    "2MASS J18080404-2213266",
    "AAVSO 1802-22",
    "AN 271.1904",
    "BAaDE ce3a-00110",
    "BD-22 4575",
    "CD-22 12589",
    "GEN# +1.00165674",
    "GSC 06276-00721",
    "Gaia DR2 4069737050648231424",
    "Gaia DR3 4069737050648231424",
    "HD 165674",
    "HIC 88838",
    "HIP 88838",
    "IRAS 18050-2213",
    "IRC -20431"
   ],
   "ascii": "VX Sgr",
   "params": [
    {
     "target": "VX Sgr",
     "param": "luminosity",
     "value": "5.01",
     "unit": "log L/L_sun",
     "limit": "none",
     "numeric": 5.01,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [
       "5.01"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "teff",
     "value": "3535",
     "unit": "K",
     "limit": "none",
     "numeric": 3535,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [
       "3535"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "spectral_type",
     "value": "M4eIa",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "distance",
     "value": "1570",
     "unit": "pc",
     "limit": "none",
     "numeric": 1.57,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [
       "1570"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "initial_mass",
     "value": "11",
     "unit": "M_sun",
     "limit": "none",
     "numeric": 11,
     "origin": "adopted",
     "cited": "Tabernero et al. (2021)",
     "note": "",
     "audit": {
      "tokens": [
       "11"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "expansion_velocity",
     "value": "22",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 22,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "22"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "mass_loss_rate",
     "value": "25e-6",
     "unit": "M_sun yr-1",
     "limit": "none",
     "numeric": 2.5e-05,
     "origin": "this_paper",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "25"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "radius",
     "value": "855",
     "unit": "R_sun",
     "limit": "none",
     "numeric": 855,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [
       "855"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "systemic_velocity",
     "value": "6.5",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 6.5,
     "origin": "this_paper",
     "cited": "",
     "note": "vLSR",
     "audit": {
      "tokens": [
       "6.5"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "shell_size",
     "value": "3400",
     "unit": "R_star",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Groenewegen & Saberi (2021)",
     "note": "CO envelope radius Rout",
     "audit": {
      "tokens": [
       "3400"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..17D"
    },
    {
     "target": "VX Sgr",
     "param": "teff",
     "value": "3500",
     "unit": "K",
     "limit": "none",
     "numeric": 3500,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "3500"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "radius",
     "value": "1.0E+14",
     "unit": "cm",
     "limit": "none",
     "numeric": 100000000000000,
     "origin": "this_paper",
     "cited": "",
     "note": "from angular diameter and distance",
     "audit": {
      "tokens": [
       "1014"
      ],
      "in_paper": false
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "mass_loss_rate",
     "value": "6.0E-05",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 6e-05,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "scaled to new distance",
     "audit": {
      "tokens": [
       "6.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "expansion_velocity",
     "value": "32.9",
     "unit": "km/s",
     "limit": "none",
     "numeric": 32.9,
     "origin": "adopted",
     "cited": "Gottlieb et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [
       "32.9"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "distance",
     "value": "1560",
     "unit": "pc",
     "limit": "none",
     "numeric": 1.56,
     "origin": "adopted",
     "cited": "Chen et al. (2007)",
     "note": "",
     "audit": {
      "tokens": [
       "1560"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "spectral_type",
     "value": "RSG",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "Stellar type, Table 1",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    },
    {
     "target": "VX Sgr",
     "param": "mass_loss_rate",
     "value": "6.1E-05",
     "unit": "M_sun/yr",
     "limit": "none",
     "numeric": 6.1e-05,
     "origin": "adopted",
     "cited": "De Beck et al. (2010)",
     "note": "original literature value at D=1570 pc (Table 3), CO empirical formula",
     "audit": {
      "tokens": [
       "6.1"
      ],
      "in_paper": true
     },
     "bibcode": "2024A&A...681A..50W"
    }
   ]
  },
  {
   "id": "vy-cma",
   "status": "curated",
   "names_seen": [
    "VY CMa"
   ],
   "found_in": [
    "2024AJ....167...94H",
    "2024ApJ...971L..43R"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "V* VY CMa",
   "resolved_by": "VY CMa",
   "name": "VY CMa",
   "otype": "s*r",
   "type": "Red supergiant",
   "ra": "07 22 58.32",
   "dec": "-25 46 03.1",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=V%2A%20VY%20CMa",
   "aliases": [
    "B 719",
    "2MASS J07225830-2546030",
    "AAVSO 0718-25",
    "ADS 6033 AB",
    "AN 60.1931",
    "CD-25 4441",
    "CPD-25 2286",
    "GCRV 4908",
    "GCRV 27369",
    "GCRV 27408",
    "GEN# +1.00058061",
    "GSC 06541-02525",
    "HD 58061",
    "HIC 35793",
    "HIP 35793"
   ],
   "ascii": "VY CMa",
   "params": [
    {
     "target": "VY CMa",
     "param": "spectral_type",
     "value": "red hypergiant",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "distance",
     "value": "1.15",
     "unit": "kpc",
     "limit": "none",
     "numeric": 1.15,
     "origin": "adopted",
     "cited": "Choi et al. (2008); Zhang et al. (2017)",
     "note": "weighted average of the two, uncertainty ≈ ± 0.08 kpc",
     "audit": {
      "tokens": [
       "1.15"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "systemic_velocity",
     "value": "22±1",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 22,
     "origin": "adopted",
     "cited": "",
     "note": "LSR velocity from OH and SiO masers",
     "audit": {
      "tokens": [
       "22",
       "1"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "teff",
     "value": "3500",
     "unit": "K",
     "limit": "none",
     "numeric": 3500,
     "origin": "adopted",
     "cited": "Wittkowski et al. 2012",
     "note": "",
     "audit": {
      "tokens": [
       "3500"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "radius",
     "value": "7",
     "unit": "AU",
     "limit": "approx",
     "numeric": null,
     "origin": "adopted",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "7"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "luminosity",
     "value": "3e5",
     "unit": "L_sun",
     "limit": "none",
     "numeric": 5.477,
     "origin": "adopted",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "3"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "initial_mass",
     "value": "30 to 35",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 32.5,
     "origin": "adopted",
     "cited": "",
     "note": "",
     "audit": {
      "tokens": [
       "30",
       "35"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "mass_loss_rate",
     "value": "4 to 6e-4",
     "unit": "M_sun yr-1",
     "limit": "range",
     "numeric": 0.0005,
     "origin": "adopted",
     "cited": "Danchi et al. 1994; Shenoy et al. 2016",
     "note": "",
     "audit": {
      "tokens": [
       "4",
       "6"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "mass_loss_rate",
     "value": "1e-3",
     "unit": "M_sun yr-1",
     "limit": "lower",
     "numeric": 0.001,
     "origin": "this_paper",
     "cited": "",
     "note": "effective rate from clumps and knots (≥0.07 M_sun) over 25–30 yr",
     "audit": {
      "tokens": [
       "10-3"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "expansion_velocity",
     "value": "30 to 40",
     "unit": "km s-1",
     "limit": "range",
     "numeric": 35,
     "origin": "this_paper",
     "cited": "",
     "note": "outer CO ejecta at 5–6 arcsec",
     "audit": {
      "tokens": [
       "30",
       "40"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "shell_mass",
     "value": "0.07",
     "unit": "M_sun",
     "limit": "lower",
     "numeric": 0.07,
     "origin": "this_paper",
     "cited": "",
     "note": "total mass lost in six outflows during the 20th-century active period",
     "audit": {
      "tokens": [
       "0.07"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "distance",
     "value": "1.14 (+0.11 -0.09)",
     "unit": "kpc",
     "limit": "none",
     "numeric": 1.14,
     "origin": "adopted",
     "cited": "Choi et al. (2008)",
     "note": "one of the two distances in the adopted weighted average",
     "audit": {
      "tokens": [
       "1.14",
       "0.11",
       "0.09"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "distance",
     "value": "1.20 (+0.13 -0.10)",
     "unit": "kpc",
     "limit": "none",
     "numeric": 1.2,
     "origin": "adopted",
     "cited": "Zhang et al. (2017)",
     "note": "one of the two distances in the adopted weighted average",
     "audit": {
      "tokens": [
       "1.20",
       "0.13",
       "0.10"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "shell_mass",
     "value": "0.05",
     "unit": "M_sun",
     "limit": "lower",
     "numeric": 0.05,
     "origin": "this_paper",
     "cited": "",
     "note": "total mass (dust + gas, gas-to-dust ratio 200) shed by the four ALMA clumps during the active period",
     "audit": {
      "tokens": [
       "0.05"
      ],
      "in_paper": true
     },
     "bibcode": "2024AJ....167...94H"
    },
    {
     "target": "VY CMa",
     "param": "current_mass",
     "value": "40",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 40,
     "origin": "adopted",
     "cited": "Decin et al. 2006; Shenoy et al. 2016; Dinh-VTrung et al. 2022",
     "note": "",
     "audit": {
      "tokens": [
       "40"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "radius",
     "value": "1.4e14",
     "unit": "cm",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Decin et al. 2006; Shenoy et al. 2016; Dinh-VTrung et al. 2022",
     "note": "R* = 1.4e14 cm; no conversion to R_sun is given",
     "audit": {
      "tokens": [
       "1.4"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "luminosity",
     "value": "5e5",
     "unit": "L_sun",
     "limit": "none",
     "numeric": 5.7,
     "origin": "adopted",
     "cited": "Decin et al. 2006; Shenoy et al. 2016; Dinh-VTrung et al. 2022",
     "note": "",
     "audit": {
      "tokens": [
       "5"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "distance",
     "value": "1140",
     "unit": "pc",
     "limit": "none",
     "numeric": 1.14,
     "origin": "adopted",
     "cited": "Decin et al. 2006; Shenoy et al. 2016; Dinh-VTrung et al. 2022",
     "note": "",
     "audit": {
      "tokens": [
       "1140"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "mass_loss_rate",
     "value": "2e-4",
     "unit": "M_sun yr-1",
     "limit": "approx",
     "numeric": 0.0002,
     "origin": "adopted",
     "cited": "Decin et al. 2006; Shenoy et al. 2016; Dinh-VTrung et al. 2022",
     "note": "",
     "audit": {
      "tokens": [
       "2"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "systemic_velocity",
     "value": "20.0",
     "unit": "km s-1",
     "limit": "none",
     "numeric": 20,
     "origin": "adopted",
     "cited": "",
     "note": "VLSR based on CO spectra",
     "audit": {
      "tokens": [
       "20.0"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "teff",
     "value": "3000-3500",
     "unit": "K",
     "limit": "range",
     "numeric": 3250,
     "origin": "adopted",
     "cited": "Wittkowski et al. 2012",
     "note": "photospheric temperature",
     "audit": {
      "tokens": [
       "3000",
       "3500"
      ],
      "in_paper": false
     },
     "bibcode": "2024ApJ...971L..43R"
    },
    {
     "target": "VY CMa",
     "param": "systemic_velocity",
     "value": "20-21",
     "unit": "km s-1",
     "limit": "range",
     "numeric": 20.5,
     "origin": "this_paper",
     "cited": "",
     "note": "LSR velocity of PO and PN lines, stated as the systemic velocity of the star",
     "audit": {
      "tokens": [
       "20",
       "21"
      ],
      "in_paper": true
     },
     "bibcode": "2024ApJ...971L..43R"
    }
   ]
  },
  {
   "id": "wb92a-895",
   "status": "curated",
   "names_seen": [
    "J004621.08+421308.2"
   ],
   "found_in": [
    "2025MNRAS.541.4049K"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "[WB92a] 895",
   "resolved_by": "LGGS J004621.08+421308.2",
   "name": "[WB92a] 895",
   "otype": "s*b",
   "type": "B[e] supergiant",
   "ra": "00 46 21.06",
   "dec": "+42 13 08.0",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=%5BWB92a%5D%20895",
   "aliases": [
    "2MASS J00462104+4213084",
    "Gaia DR2 375332759593218432",
    "Gaia DR3 375332759593218432",
    "LGGS J004621.08+421308.2",
    "TIC 191548218",
    "[AMB2011] HII 3794",
    "[MLV92] 459351",
    "[WB92a] 895"
   ],
   "overrides": {
    "J004621.08+421308.2": {
     "type": "B[e] supergiant",
     "reason": "2025MNRAS.541.4049K classifies it as a B[e] supergiant candidate in M31; SIMBAD lists a blue supergiant."
    }
   },
   "ascii": "[WB92a] 895",
   "params": [
    {
     "target": "J004621.08+421308.2",
     "param": "spectral_type",
     "value": "B[e]SG",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "tentative new classification",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004621.08+421308.2",
     "param": "teff",
     "value": "10000-15000",
     "unit": "K",
     "limit": "range",
     "numeric": 12500,
     "origin": "adopted",
     "cited": "Sarkisyan et al. (2020)",
     "note": "",
     "audit": {
      "tokens": [
       "10000",
       "15000"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004621.08+421308.2",
     "param": "luminosity",
     "value": "5.0 - 5.1",
     "unit": "log L/L_sun",
     "limit": "range",
     "numeric": 5.05,
     "origin": "adopted",
     "cited": "Humphreys et al. 2014; Gordon et al. 2016",
     "note": "range quoted jointly for the two CO-emitting objects",
     "audit": {
      "tokens": [
       "5.0",
       "5.1"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004621.08+421308.2",
     "param": "teff",
     "value": "9000",
     "unit": "K",
     "limit": "approx",
     "numeric": 9000,
     "origin": "adopted",
     "cited": "Gordon et al. (2016)",
     "note": "earlier estimate, superseded by Sarkisyan et al. (2020)",
     "audit": {
      "tokens": [
       "9000"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004621.08+421308.2",
     "param": "spectral_type",
     "value": "A0",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Gordon et al. (2016)",
     "note": "literature spectral type",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    },
    {
     "target": "J004621.08+421308.2",
     "param": "initial_mass",
     "value": "20",
     "unit": "M_sun",
     "limit": "approx",
     "numeric": 20,
     "origin": "adopted",
     "cited": "Ekström et al. 2012",
     "note": "tracks for a 20 M_sun star said to approximately represent the evolution of the object",
     "audit": {
      "tokens": [
       "20"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.541.4049K"
    }
   ]
  },
  {
   "id": "wray-16-232",
   "status": "curated",
   "names_seen": [
    "WRAY 16-232"
   ],
   "found_in": [
    "2025MNRAS.543.3214A"
   ],
   "summary": "",
   "distance_kpc": null,
   "resolved": true,
   "simbad_id": "WRAY 16-232",
   "resolved_by": "WRAY 16-232",
   "name": "WRAY 16-232",
   "otype": "Be*",
   "type": "LBV candidate",
   "ra": "16 43 16.37",
   "dec": "-46 00 42.4",
   "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident=WRAY%2016-232",
   "aliases": [
    "2MASS J16431636-4600424",
    "DENIS J164316.3-460042",
    "VRMF 115",
    "ESO 277-7",
    "Gaia DR2 5943135780115239680",
    "Gaia DR3 5943135780115239680",
    "Hen 2-179",
    "IRAS 16396-4555",
    "MGE G338.9975-00.0082",
    "PK 339+00 2",
    "SS73 63",
    "TIC 234431729",
    "WRAY 16-232",
    "[GKF2010] MN46",
    "[SPK2012] MWP1G338998-000098"
   ],
   "overrides": {
    "WRAY 16-232": {
     "type": "LBV candidate",
     "reason": "2025MNRAS.543.3214A: 'candidate luminous blue variable WRAY 16-232' (title); SIMBAD lists a Be star."
    }
   },
   "ascii": "WRAY 16-232",
   "params": [
    {
     "target": "WRAY 16-232",
     "param": "spectral_type",
     "value": "candidate LBV",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Gvaramadze et al. (2010)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "distance",
     "value": "2.1 ± 0.5",
     "unit": "kpc",
     "limit": "none",
     "numeric": 2.1,
     "origin": "adopted",
     "cited": "Gaia Collaboration et al. 2023",
     "note": "",
     "audit": {
      "tokens": [
       "2.1",
       "0.5"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "expansion_velocity",
     "value": "244",
     "unit": "km s-1",
     "limit": "upper",
     "numeric": 244,
     "origin": "this_paper",
     "cited": "",
     "note": "upper limit on the wind terminal velocity, from the blue edge of the H-alpha P Cygni absorption in May 2016",
     "audit": {
      "tokens": [
       "244"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "shell_size",
     "value": "0.70",
     "unit": "pc",
     "limit": "none",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "shell radius of 1.2 arcmin from the MIPS 24 um image",
     "audit": {
      "tokens": [
       "0.70"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "shell_size",
     "value": "0.49 x 0.49",
     "unit": "pc",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Gvaramadze et al. 2010; Mahy et al. 2022",
     "note": "size of the 24 um nebula",
     "audit": {
      "tokens": [
       "0.49",
       "0.49"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "binarity",
     "value": "companion at 0.3 mas (~0.63 au), 3.7 mag fainter",
     "unit": "",
     "limit": "none",
     "numeric": null,
     "origin": "adopted",
     "cited": "Mahy et al. (2022)",
     "note": "",
     "audit": {
      "tokens": [],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "age",
     "value": "7,000",
     "unit": "yr",
     "limit": "approx",
     "numeric": null,
     "origin": "this_paper",
     "cited": "",
     "note": "shell expansion timescale, assuming a wind velocity of 100 km/s and a 0.7 pc radius",
     "audit": {
      "tokens": [
       "7000"
      ],
      "in_paper": false
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "teff",
     "value": "12,000-30,000",
     "unit": "K",
     "limit": "range",
     "numeric": 21000,
     "origin": "adopted",
     "cited": "Kogure & Leung 2007",
     "note": "typical LBV quiescent-phase temperature assumed for WRAY 16-232 to estimate G0",
     "audit": {
      "tokens": [
       "12000",
       "30000"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "luminosity",
     "value": "1e5 - 1e6",
     "unit": "L_sun",
     "limit": "range",
     "numeric": 5.5,
     "origin": "adopted",
     "cited": "Humphreys & Davidson 1994",
     "note": "typical L_bol range for LBV candidates, used to estimate G0 at the shell radius",
     "audit": {
      "tokens": [
       "105",
       "106"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    },
    {
     "target": "WRAY 16-232",
     "param": "expansion_velocity",
     "value": "244-289",
     "unit": "km s-1",
     "limit": "range",
     "numeric": 266.5,
     "origin": "this_paper",
     "cited": "",
     "note": "H-alpha terminal velocity over seven SALT epochs, 2016-2022 (Table 2)",
     "audit": {
      "tokens": [
       "244",
       "289"
      ],
      "in_paper": true
     },
     "bibcode": "2025MNRAS.543.3214A"
    }
   ]
  }
 ],
 "species": {
  "13CO": {
   "key": "13CO",
   "parent": "CO",
   "html": "<sup>13</sup>CO",
   "name": "carbon monoxide",
   "family": "C-bearing",
   "isotopologue": true,
   "mass": 28.9983,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "O"
   ],
   "isotopes": [
    "13C"
   ],
   "charge": 0,
   "cyclic": false
  },
  "13CS": {
   "key": "13CS",
   "parent": "CS",
   "html": "<sup>13</sup>CS",
   "name": "carbon monosulfide",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 44.9754,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "S"
   ],
   "isotopes": [
    "13C"
   ],
   "charge": 0,
   "cyclic": false
  },
  "29SiO": {
   "key": "29SiO",
   "parent": "SiO",
   "html": "<sup>29</sup>SiO",
   "name": "silicon monoxide",
   "family": "Si-bearing",
   "isotopologue": true,
   "mass": 44.9714,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "O"
   ],
   "isotopes": [
    "29Si"
   ],
   "charge": 0,
   "cyclic": false
  },
  "29SiS": {
   "key": "29SiS",
   "parent": "SiS",
   "html": "<sup>29</sup>SiS",
   "name": "silicon monosulfide",
   "family": "Si-bearing",
   "isotopologue": true,
   "mass": 60.9486,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "S"
   ],
   "isotopes": [
    "29Si"
   ],
   "charge": 0,
   "cyclic": false
  },
  "30SiO": {
   "key": "30SiO",
   "parent": "SiO",
   "html": "<sup>30</sup>SiO",
   "name": "silicon monoxide",
   "family": "Si-bearing",
   "isotopologue": true,
   "mass": 45.9687,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "O"
   ],
   "isotopes": [
    "30Si"
   ],
   "charge": 0,
   "cyclic": false
  },
  "30SiS": {
   "key": "30SiS",
   "parent": "SiS",
   "html": "<sup>30</sup>SiS",
   "name": "silicon monosulfide",
   "family": "Si-bearing",
   "isotopologue": true,
   "mass": 61.9458,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "S"
   ],
   "isotopes": [
    "30Si"
   ],
   "charge": 0,
   "cyclic": false
  },
  "33SO": {
   "key": "33SO",
   "parent": "SO",
   "html": "<sup>33</sup>SO",
   "name": "sulfur monoxide",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 48.9664,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [
    "33S"
   ],
   "charge": 0,
   "cyclic": false
  },
  "34SO": {
   "key": "34SO",
   "parent": "SO",
   "html": "<sup>34</sup>SO",
   "name": "sulfur monoxide",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 49.9628,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [
    "34S"
   ],
   "charge": 0,
   "cyclic": false
  },
  "34SO2": {
   "key": "34SO2",
   "parent": "SO2",
   "html": "<sup>34</sup>SO<sub>2</sub>",
   "name": "sulfur dioxide",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 65.9577,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [
    "34S"
   ],
   "charge": 0,
   "cyclic": false
  },
  "AlCl": {
   "key": "AlCl",
   "parent": "AlCl",
   "html": "AlCl",
   "name": "aluminium monochloride",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 61.9504,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Al",
    "Cl"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "AlF": {
   "key": "AlF",
   "parent": "AlF",
   "html": "AlF",
   "name": "aluminium monofluoride",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 45.9799,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Al",
    "F"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "AlO": {
   "key": "AlO",
   "parent": "AlO",
   "html": "AlO",
   "name": "aluminium monoxide",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 42.9765,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Al",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "AlOH": {
   "key": "AlOH",
   "parent": "AlOH",
   "html": "AlOH",
   "name": "aluminium hydroxide",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 43.9843,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "Al",
    "O",
    "H"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "C17O": {
   "key": "C17O",
   "parent": "CO",
   "html": "C<sup>17</sup>O",
   "name": "carbon monoxide",
   "family": "C-bearing",
   "isotopologue": true,
   "mass": 28.9991,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "O"
   ],
   "isotopes": [
    "17O"
   ],
   "charge": 0,
   "cyclic": false
  },
  "C18O": {
   "key": "C18O",
   "parent": "CO",
   "html": "C<sup>18</sup>O",
   "name": "carbon monoxide",
   "family": "C-bearing",
   "isotopologue": true,
   "mass": 29.9992,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "O"
   ],
   "isotopes": [
    "18O"
   ],
   "charge": 0,
   "cyclic": false
  },
  "C60": {
   "key": "C60",
   "parent": "C60",
   "html": "C<sub>60</sub>",
   "name": "",
   "family": "C-bearing",
   "isotopologue": false,
   "mass": 720.0,
   "n_atoms": 60,
   "shape": "60-atomic",
   "elements": [
    "C"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "CO": {
   "key": "CO",
   "parent": "CO",
   "html": "CO",
   "name": "carbon monoxide",
   "family": "C-bearing",
   "isotopologue": false,
   "mass": 27.9949,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "CS": {
   "key": "CS",
   "parent": "CS",
   "html": "CS",
   "name": "carbon monosulfide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 43.9721,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "C",
    "S"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "H13CN": {
   "key": "H13CN",
   "parent": "HCN",
   "html": "H<sup>13</sup>CN",
   "name": "hydrogen cyanide",
   "family": "N-bearing",
   "isotopologue": true,
   "mass": 28.0143,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "H",
    "C",
    "N"
   ],
   "isotopes": [
    "13C"
   ],
   "charge": 0,
   "cyclic": false
  },
  "H2": {
   "key": "H2",
   "parent": "H2",
   "html": "H<sub>2</sub>",
   "name": "molecular hydrogen",
   "family": "O/H-bearing",
   "isotopologue": false,
   "mass": 2.0156,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "H"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "H233S": {
   "key": "H233S",
   "parent": "H2S",
   "html": "H<sub>2</sub><sup>33</sup>S",
   "name": "hydrogen sulfide",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 34.9871,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "H",
    "S"
   ],
   "isotopes": [
    "33S"
   ],
   "charge": 0,
   "cyclic": false
  },
  "H2O": {
   "key": "H2O",
   "parent": "H2O",
   "html": "H<sub>2</sub>O",
   "name": "water",
   "family": "O/H-bearing",
   "isotopologue": false,
   "mass": 18.0106,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "H",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "H2S": {
   "key": "H2S",
   "parent": "H2S",
   "html": "H<sub>2</sub>S",
   "name": "hydrogen sulfide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 33.9877,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "H",
    "S"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "HCN": {
   "key": "HCN",
   "parent": "HCN",
   "html": "HCN",
   "name": "hydrogen cyanide",
   "family": "N-bearing",
   "isotopologue": false,
   "mass": 27.0109,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "H",
    "C",
    "N"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "K37Cl": {
   "key": "K37Cl",
   "parent": "KCl",
   "html": "K<sup>37</sup>Cl",
   "name": "potassium chloride",
   "family": "Metal-bearing",
   "isotopologue": true,
   "mass": 75.9296,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "K",
    "Cl"
   ],
   "isotopes": [
    "37Cl"
   ],
   "charge": 0,
   "cyclic": false
  },
  "KCl": {
   "key": "KCl",
   "parent": "KCl",
   "html": "KCl",
   "name": "potassium chloride",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 73.9326,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "K",
    "Cl"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "NS": {
   "key": "NS",
   "parent": "NS",
   "html": "NS",
   "name": "nitrogen sulfide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 45.9751,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "N",
    "S"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "Na37Cl": {
   "key": "Na37Cl",
   "parent": "NaCl",
   "html": "Na<sup>37</sup>Cl",
   "name": "sodium chloride",
   "family": "Metal-bearing",
   "isotopologue": true,
   "mass": 59.9557,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Na",
    "Cl"
   ],
   "isotopes": [
    "37Cl"
   ],
   "charge": 0,
   "cyclic": false
  },
  "NaCl": {
   "key": "NaCl",
   "parent": "NaCl",
   "html": "NaCl",
   "name": "sodium chloride",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 57.9586,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Na",
    "Cl"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "OCS": {
   "key": "OCS",
   "parent": "OCS",
   "html": "OCS",
   "name": "carbonyl sulfide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 59.967,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "O",
    "C",
    "S"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "OH": {
   "key": "OH",
   "parent": "OH",
   "html": "OH",
   "name": "hydroxyl",
   "family": "O/H-bearing",
   "isotopologue": false,
   "mass": 17.0027,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "O",
    "H"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "PAH": {
   "key": "PAH",
   "parent": "PAH",
   "html": "PAH",
   "name": "",
   "family": "P-bearing",
   "isotopologue": false,
   "mass": null,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "P",
    "A",
    "H"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "PN": {
   "key": "PN",
   "parent": "PN",
   "html": "PN",
   "name": "phosphorus nitride",
   "family": "P-bearing",
   "isotopologue": false,
   "mass": 44.9768,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "P",
    "N"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "PO": {
   "key": "PO",
   "parent": "PO",
   "html": "PO",
   "name": "phosphorus monoxide",
   "family": "P-bearing",
   "isotopologue": false,
   "mass": 46.9687,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "P",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "SO": {
   "key": "SO",
   "parent": "SO",
   "html": "SO",
   "name": "sulfur monoxide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 47.967,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "SO17O": {
   "key": "SO17O",
   "parent": "SOO",
   "html": "SO<sup>17</sup>O",
   "name": "",
   "family": "S-bearing",
   "isotopologue": true,
   "mass": 64.9661,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [
    "17O"
   ],
   "charge": 0,
   "cyclic": false
  },
  "SO2": {
   "key": "SO2",
   "parent": "SO2",
   "html": "SO<sub>2</sub>",
   "name": "sulfur dioxide",
   "family": "S-bearing",
   "isotopologue": false,
   "mass": 63.9619,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "S",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "Si33S": {
   "key": "Si33S",
   "parent": "SiS",
   "html": "Si<sup>33</sup>S",
   "name": "silicon monosulfide",
   "family": "Si-bearing",
   "isotopologue": true,
   "mass": 60.9484,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "S"
   ],
   "isotopes": [
    "33S"
   ],
   "charge": 0,
   "cyclic": false
  },
  "SiO": {
   "key": "SiO",
   "parent": "SiO",
   "html": "SiO",
   "name": "silicon monoxide",
   "family": "Si-bearing",
   "isotopologue": false,
   "mass": 43.9718,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "SiS": {
   "key": "SiS",
   "parent": "SiS",
   "html": "SiS",
   "name": "silicon monosulfide",
   "family": "Si-bearing",
   "isotopologue": false,
   "mass": 59.949,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Si",
    "S"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "TiO": {
   "key": "TiO",
   "parent": "TiO",
   "html": "TiO",
   "name": "titanium monoxide",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 63.9429,
   "n_atoms": 2,
   "shape": "diatomic",
   "elements": [
    "Ti",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  },
  "TiO2": {
   "key": "TiO2",
   "parent": "TiO2",
   "html": "TiO<sub>2</sub>",
   "name": "titanium dioxide",
   "family": "Metal-bearing",
   "isotopologue": false,
   "mass": 79.9378,
   "n_atoms": 3,
   "shape": "triatomic",
   "elements": [
    "Ti",
    "O"
   ],
   "isotopes": [],
   "charge": 0,
   "cyclic": false
  }
 },
 "papers": [
  {
   "bibcode": "2024A&A...681A..17D",
   "title": "ALMA detection of CO rotational line emission in red supergiant stars of the massive young star cluster RSGC1. Determination of a new mass-loss rate prescription for red supergiants",
   "year": 2024,
   "first_author": "Decin, L.",
   "second_author": "Richards, A. M. S.",
   "n_authors": 4,
   "journal": "Astronomy and Astrophysics",
   "volume": "681",
   "page": "A17",
   "doi": "10.1051/0004-6361/202244635",
   "arxiv": "2303.09385",
   "citations": 42,
   "stars": [
    "f01",
    "f02",
    "f03",
    "f04",
    "f13",
    "f05",
    "f06",
    "f07",
    "f08",
    "f09",
    "f10",
    "f11",
    "f12",
    "f14",
    "f15",
    "alf-ori",
    "mu-cep",
    "vx-sgr"
   ],
   "target_ids": {
    "F01": "f01",
    "F02": "f02",
    "F03": "f03",
    "F04": "f04",
    "F13": "f13",
    "F05": "f05",
    "F06": "f06",
    "F07": "f07",
    "F08": "f08",
    "F09": "f09",
    "F10": "f10",
    "F11": "f11",
    "F12": "f12",
    "F14": "f14",
    "F15": "f15",
    "α Ori": "alf-ori",
    "µ Cep": "mu-cep",
    "VX Sgr": "vx-sgr"
   },
   "search_year": 2024,
   "control": false,
   "label": "Decin et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2303.09385",
   "fulltext": false,
   "by_star": {
    "f01": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f02": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f03": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f04": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f13": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f05": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f06": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f07": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f08": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f09": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f10": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f11": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f12": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f14": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "f15": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (line spw, CO(2-1))",
       "spectral_coverage": "1.875 GHz line spw covering CO(2-1) at 230.538 GHz",
       "sensitivity": "σrms∼1.9 mJy at 3 km s-1 resolution",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 3,
        "location": "Sect. 2",
        "quote": "at 3km s-1 velocity resolution (approximately 4 input channels), adjusted to constant velocity in the Local Standard of Rest frame (vLSR) with respect to the CO(2-1) rest frequency of 230.538GHz. We obtained σrms∼1.9 mJy."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         1.875,
         1.875
        ],
        [
         1.0,
         2.0
        ],
        [
         230.538,
         230.538
        ]
       ]
      },
      {
       "targets": [
        "F01",
        "F02",
        "F03",
        "F04",
        "F05",
        "F06",
        "F07",
        "F08",
        "F09",
        "F10",
        "F11",
        "F12",
        "F13",
        "F14",
        "F15"
       ],
       "facility": "ALMA Band 6 (continuum spws)",
       "spectral_coverage": "two 2 GHz spw centred at 228.5 GHz and 213 GHz",
       "sensitivity": "per-channel σrms ∼0.6 mJy (15.625 MHz channels)",
       "beam": "0.49\" x 0.37\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "and two 'continuum' 2GHz spw with 128 channels each centred at 228.5GHz and 213GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         2.0,
         2.0
        ],
        [
         228.5,
         228.5
        ],
        [
         213.0,
         213.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "alf-ori": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "α Ori",
        "µ Cep",
        "VX Sgr"
       ],
       "facility": "JCMT",
       "spectral_coverage": "CO(2-1), CO(3-2), CO(4-3)",
       "sensitivity": "",
       "beam": "19.7\", 13.2\", 10.8\"",
       "evidence": {
        "page": 27,
        "location": "App. G",
        "quote": "The beam size of the JCMT CO(2-1), CO(3-2), and CO(4-3) data are 19. ′′7, 13. ′′2, and 10. ′′8, respectively."
       },
       "audit": {
        "verdict": "exact",
        "page": 27
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "mu-cep": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "α Ori",
        "µ Cep",
        "VX Sgr"
       ],
       "facility": "JCMT",
       "spectral_coverage": "CO(2-1), CO(3-2), CO(4-3)",
       "sensitivity": "",
       "beam": "19.7\", 13.2\", 10.8\"",
       "evidence": {
        "page": 27,
        "location": "App. G",
        "quote": "The beam size of the JCMT CO(2-1), CO(3-2), and CO(4-3) data are 19. ′′7, 13. ′′2, and 10. ′′8, respectively."
       },
       "audit": {
        "verdict": "exact",
        "page": 27
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    },
    "vx-sgr": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "α Ori",
        "µ Cep",
        "VX Sgr"
       ],
       "facility": "JCMT",
       "spectral_coverage": "CO(2-1), CO(3-2), CO(4-3)",
       "sensitivity": "",
       "beam": "19.7\", 13.2\", 10.8\"",
       "evidence": {
        "page": 27,
        "location": "App. G",
        "quote": "The beam size of the JCMT CO(2-1), CO(3-2), and CO(4-3) data are 19. ′′7, 13. ′′2, and 10. ′′8, respectively."
       },
       "audit": {
        "verdict": "exact",
        "page": 27
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper covers ALMA Band 6 observations of 15 evolved stars in RSGC1: CO(2-1) was detected in five RSGs, whose gas mass-loss rates were derived with GASTRONOOM non-LTE modelling. SiO v=3 J=5-4 was seen in the same five stars, and neither line was detected in the other ten. It also reanalyses JCMT CO(2-1), CO(3-2) and CO(4-3) data for α Ori, µ Cep and VX Sgr. VY CMa was left out because its values are only cited from Decin et al. (2006).",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "c876eac415ff518769c062c239d2b8570f7b8569581f8dc0dc28c0fef91ad377",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "3abbf53b01f17da0621df192b91550451dcc1d45a82bc60f46f63aa5303a5b38",
      "finished": "2026-09-30T22:18:39+00:00",
      "conversation_id": "b64f0d27-b9bb-4799-947c-6979ff0f51fe"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 33
  },
  {
   "bibcode": "2024A&A...681A..50W",
   "title": "ATOMIUM: Molecular inventory of 17 oxygen-rich evolved stars observed with ALMA",
   "year": 2024,
   "first_author": "Wallström, S. H. J.",
   "second_author": "Danilovich, T.",
   "n_authors": 38,
   "journal": "Astronomy and Astrophysics",
   "volume": "681",
   "page": "A50",
   "doi": "10.1051/0004-6361/202347632",
   "arxiv": "2312.03467",
   "citations": 22,
   "stars": [
    "kw-sgr",
    "ah-sco",
    "vx-sgr"
   ],
   "target_ids": {
    "KW Sgr": "kw-sgr",
    "AH Sco": "ah-sco",
    "VX Sgr": "vx-sgr"
   },
   "search_year": 2024,
   "control": false,
   "label": "Wallström et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2312.03467",
   "fulltext": false,
   "by_star": {
    "kw-sgr": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "KW Sgr",
        "AH Sco",
        "VX Sgr"
       ],
       "facility": "ALMA Band 6 (ATOMIUM, 16 tunings, three array configurations)",
       "spectral_coverage": "∼213-270 GHz",
       "sensitivity": "∼ 1-5 mJy per spectral channel (0.9765625 MHz, 1.1-1.4 km s-1)",
       "beam": "∼0.02″-0.05″ (high), ∼0.2″-0.5″ (medium), ∼0.8″-1.4″ (low)",
       "evidence": {
        "page": 3,
        "location": "Sect. 2.1",
        "quote": "The ATOMIUM ALMA Large Programme covers a frequency range of ∼213-270 GHz in 16 spectral tunings, with a total bandwidth of 27 GHz."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         213.0,
         270.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 13,
     "notes": "The paper gives the molecular inventory from ALMA Band 6 (ATOMIUM) for 17 O-rich AGB stars and red supergiants. Records were extracted only for the three RSGs (KW Sgr, AH Sco, VX Sgr), using the detections the paper assigns to them in Fig. 1 and the text, plus the 29Si/30Si ratio from SiS isotopologues in VX Sgr. The AGB stars are outside the atlas scope.",
     "audit_summary": {
      "exact": 13
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "3098e395804a75c6538f3350bb9604c95cee022899db4a3cb8b267f7e1aef28e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d4b4ea9e5a1307c61e2bbca9a8c1a0643675a12b4bea1b23b6036aea8ff94a26",
      "finished": "2026-09-30T22:19:30+00:00",
      "conversation_id": "5faca5fc-183a-4b1d-a967-799888615eef"
     }
    },
    "ah-sco": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "KW Sgr",
        "AH Sco",
        "VX Sgr"
       ],
       "facility": "ALMA Band 6 (ATOMIUM, 16 tunings, three array configurations)",
       "spectral_coverage": "∼213-270 GHz",
       "sensitivity": "∼ 1-5 mJy per spectral channel (0.9765625 MHz, 1.1-1.4 km s-1)",
       "beam": "∼0.02″-0.05″ (high), ∼0.2″-0.5″ (medium), ∼0.8″-1.4″ (low)",
       "evidence": {
        "page": 3,
        "location": "Sect. 2.1",
        "quote": "The ATOMIUM ALMA Large Programme covers a frequency range of ∼213-270 GHz in 16 spectral tunings, with a total bandwidth of 27 GHz."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         213.0,
         270.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 27,
     "notes": "The paper gives the molecular inventory from ALMA Band 6 (ATOMIUM) for 17 O-rich AGB stars and red supergiants. Records were extracted only for the three RSGs (KW Sgr, AH Sco, VX Sgr), using the detections the paper assigns to them in Fig. 1 and the text, plus the 29Si/30Si ratio from SiS isotopologues in VX Sgr. The AGB stars are outside the atlas scope.",
     "audit_summary": {
      "exact": 27
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "3098e395804a75c6538f3350bb9604c95cee022899db4a3cb8b267f7e1aef28e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d4b4ea9e5a1307c61e2bbca9a8c1a0643675a12b4bea1b23b6036aea8ff94a26",
      "finished": "2026-09-30T22:19:30+00:00",
      "conversation_id": "5faca5fc-183a-4b1d-a967-799888615eef"
     }
    },
    "vx-sgr": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "KW Sgr",
        "AH Sco",
        "VX Sgr"
       ],
       "facility": "ALMA Band 6 (ATOMIUM, 16 tunings, three array configurations)",
       "spectral_coverage": "∼213-270 GHz",
       "sensitivity": "∼ 1-5 mJy per spectral channel (0.9765625 MHz, 1.1-1.4 km s-1)",
       "beam": "∼0.02″-0.05″ (high), ∼0.2″-0.5″ (medium), ∼0.8″-1.4″ (low)",
       "evidence": {
        "page": 3,
        "location": "Sect. 2.1",
        "quote": "The ATOMIUM ALMA Large Programme covers a frequency range of ∼213-270 GHz in 16 spectral tunings, with a total bandwidth of 27 GHz."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         213.0,
         270.0
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 31,
     "notes": "The paper gives the molecular inventory from ALMA Band 6 (ATOMIUM) for 17 O-rich AGB stars and red supergiants. Records were extracted only for the three RSGs (KW Sgr, AH Sco, VX Sgr), using the detections the paper assigns to them in Fig. 1 and the text, plus the 29Si/30Si ratio from SiS isotopologues in VX Sgr. The AGB stars are outside the atlas scope.",
     "audit_summary": {
      "exact": 31
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "3098e395804a75c6538f3350bb9604c95cee022899db4a3cb8b267f7e1aef28e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d4b4ea9e5a1307c61e2bbca9a8c1a0643675a12b4bea1b23b6036aea8ff94a26",
      "finished": "2026-09-30T22:19:30+00:00",
      "conversation_id": "5faca5fc-183a-4b1d-a967-799888615eef"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 71
  },
  {
   "bibcode": "2024A&A...683A..19G",
   "title": "The effect of winds on atmospheric layers of red supergiants II. Modelling VLTI/GRAVITY and MATISSE observations of AH Sco, KW Sgr, V602 Car, CK Car, and V460 Car",
   "year": 2024,
   "first_author": "González-Torà, G.",
   "second_author": "Wittkowski, M.",
   "n_authors": 4,
   "journal": "Astronomy and Astrophysics",
   "volume": "683",
   "page": "A19",
   "doi": "10.1051/0004-6361/202348047",
   "arxiv": "2312.12521",
   "citations": 8,
   "stars": [
    "ah-sco",
    "kw-sgr",
    "v602-car",
    "ck-car",
    "v460-car"
   ],
   "target_ids": {
    "AH Sco": "ah-sco",
    "KW Sgr": "kw-sgr",
    "V602 Car": "v602-car",
    "CK Car": "ck-car",
    "V460 Car": "v460-car"
   },
   "search_year": 2024,
   "control": false,
   "label": "González-Torà et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2312.12521",
   "fulltext": false,
   "by_star": {
    "ah-sco": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "AH Sco",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/GRAVITY K band (HIGH resolution R~4000)",
       "spectral_coverage": "1.8 < λ < 2.4µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "For the GRAVITY observations (1.8 < λ < 2.4µm), the targets were observed as snapshots with single split-polarisation mode and the medium interferometric baseline configuration."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         166551.366,
         166551.366
        ],
        [
         124913.524,
         124913.524
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE L and M bands (GRA4MAT, MED R~500)",
       "spectral_coverage": "2.8 < λ < 5µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "Our observations were all taken with the new GRA4MAT mode, to obtain the full wavelength coverage of 2.8 < λ < 5µm at medium spectral resolution in the L and M bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         107068.735,
         107068.735
        ],
        [
         59958.492,
         59958.492
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE N band",
       "spectral_coverage": "8 < λ < 13µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "The instrument is optimised for the L (2.8 < λ < 4.1µm), M (4.5 < λ < 5µm) and N (8 < λ < 13µm) bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         37474.057,
         37474.057
        ],
        [
         23060.958,
         23060.958
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper uses VLTI GRAVITY (K band), MATISSE (L, M and N bands) and archival AMBER (KW Sgr) spectro-interferometry of five RSGs, fitted with a MARCS+wind model. From the extended atmospheric (MOLsphere) layers, CO, H2O and SiO were extracted per target. No column densities or temperatures are derived for individual species, so the records carry no quantities; only the mass-loss rates and adopted model parameters are recorded as stellar parameters.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "0afb9707574cea5e6c2c27b15018af4686d2a82e5cebf6440ab7df7c78f41908",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d74abacd0f71518a7fba07ba498c36a8e8dd5ab3344e0e0feaec5eba81f1e183",
      "finished": "2026-09-30T22:15:57+00:00",
      "conversation_id": "3c96425e-6008-4c63-9457-6587d88672d0"
     }
    },
    "kw-sgr": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE L and M bands (GRA4MAT, MED R~500)",
       "spectral_coverage": "2.8 < λ < 5µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "Our observations were all taken with the new GRA4MAT mode, to obtain the full wavelength coverage of 2.8 < λ < 5µm at medium spectral resolution in the L and M bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         107068.735,
         107068.735
        ],
        [
         59958.492,
         59958.492
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE N band",
       "spectral_coverage": "8 < λ < 13µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "The instrument is optimised for the L (2.8 < λ < 4.1µm), M (4.5 < λ < 5µm) and N (8 < λ < 13µm) bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         37474.057,
         37474.057
        ],
        [
         23060.958,
         23060.958
        ]
       ]
      },
      {
       "targets": [
        "KW Sgr"
       ],
       "facility": "VLTI/AMBER K band (medium resolution R~1500, archival)",
       "spectral_coverage": "K - 2.1 µm and K - 2.3 µm bands",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 3,
        "location": "Sect. 2.2",
        "quote": "The data were taken using the AMBER medium-resolution mode R∼1500 in the K - 2.1 µm and K - 2.3 µm bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": [
        [
         142758.313,
         142758.313
        ],
        [
         130344.547,
         130344.547
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper uses VLTI GRAVITY (K band), MATISSE (L, M and N bands) and archival AMBER (KW Sgr) spectro-interferometry of five RSGs, fitted with a MARCS+wind model. From the extended atmospheric (MOLsphere) layers, CO, H2O and SiO were extracted per target. No column densities or temperatures are derived for individual species, so the records carry no quantities; only the mass-loss rates and adopted model parameters are recorded as stellar parameters.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "0afb9707574cea5e6c2c27b15018af4686d2a82e5cebf6440ab7df7c78f41908",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d74abacd0f71518a7fba07ba498c36a8e8dd5ab3344e0e0feaec5eba81f1e183",
      "finished": "2026-09-30T22:15:57+00:00",
      "conversation_id": "3c96425e-6008-4c63-9457-6587d88672d0"
     }
    },
    "v602-car": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "AH Sco",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/GRAVITY K band (HIGH resolution R~4000)",
       "spectral_coverage": "1.8 < λ < 2.4µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "For the GRAVITY observations (1.8 < λ < 2.4µm), the targets were observed as snapshots with single split-polarisation mode and the medium interferometric baseline configuration."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         166551.366,
         166551.366
        ],
        [
         124913.524,
         124913.524
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE L and M bands (GRA4MAT, MED R~500)",
       "spectral_coverage": "2.8 < λ < 5µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "Our observations were all taken with the new GRA4MAT mode, to obtain the full wavelength coverage of 2.8 < λ < 5µm at medium spectral resolution in the L and M bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         107068.735,
         107068.735
        ],
        [
         59958.492,
         59958.492
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE N band",
       "spectral_coverage": "8 < λ < 13µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "The instrument is optimised for the L (2.8 < λ < 4.1µm), M (4.5 < λ < 5µm) and N (8 < λ < 13µm) bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         37474.057,
         37474.057
        ],
        [
         23060.958,
         23060.958
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper uses VLTI GRAVITY (K band), MATISSE (L, M and N bands) and archival AMBER (KW Sgr) spectro-interferometry of five RSGs, fitted with a MARCS+wind model. From the extended atmospheric (MOLsphere) layers, CO, H2O and SiO were extracted per target. No column densities or temperatures are derived for individual species, so the records carry no quantities; only the mass-loss rates and adopted model parameters are recorded as stellar parameters.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "0afb9707574cea5e6c2c27b15018af4686d2a82e5cebf6440ab7df7c78f41908",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d74abacd0f71518a7fba07ba498c36a8e8dd5ab3344e0e0feaec5eba81f1e183",
      "finished": "2026-09-30T22:15:57+00:00",
      "conversation_id": "3c96425e-6008-4c63-9457-6587d88672d0"
     }
    },
    "ck-car": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "AH Sco",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/GRAVITY K band (HIGH resolution R~4000)",
       "spectral_coverage": "1.8 < λ < 2.4µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "For the GRAVITY observations (1.8 < λ < 2.4µm), the targets were observed as snapshots with single split-polarisation mode and the medium interferometric baseline configuration."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         166551.366,
         166551.366
        ],
        [
         124913.524,
         124913.524
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE L and M bands (GRA4MAT, MED R~500)",
       "spectral_coverage": "2.8 < λ < 5µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "Our observations were all taken with the new GRA4MAT mode, to obtain the full wavelength coverage of 2.8 < λ < 5µm at medium spectral resolution in the L and M bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         107068.735,
         107068.735
        ],
        [
         59958.492,
         59958.492
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE N band",
       "spectral_coverage": "8 < λ < 13µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "The instrument is optimised for the L (2.8 < λ < 4.1µm), M (4.5 < λ < 5µm) and N (8 < λ < 13µm) bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         37474.057,
         37474.057
        ],
        [
         23060.958,
         23060.958
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper uses VLTI GRAVITY (K band), MATISSE (L, M and N bands) and archival AMBER (KW Sgr) spectro-interferometry of five RSGs, fitted with a MARCS+wind model. From the extended atmospheric (MOLsphere) layers, CO, H2O and SiO were extracted per target. No column densities or temperatures are derived for individual species, so the records carry no quantities; only the mass-loss rates and adopted model parameters are recorded as stellar parameters.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "0afb9707574cea5e6c2c27b15018af4686d2a82e5cebf6440ab7df7c78f41908",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d74abacd0f71518a7fba07ba498c36a8e8dd5ab3344e0e0feaec5eba81f1e183",
      "finished": "2026-09-30T22:15:57+00:00",
      "conversation_id": "3c96425e-6008-4c63-9457-6587d88672d0"
     }
    },
    "v460-car": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "AH Sco",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/GRAVITY K band (HIGH resolution R~4000)",
       "spectral_coverage": "1.8 < λ < 2.4µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "For the GRAVITY observations (1.8 < λ < 2.4µm), the targets were observed as snapshots with single split-polarisation mode and the medium interferometric baseline configuration."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         166551.366,
         166551.366
        ],
        [
         124913.524,
         124913.524
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE L and M bands (GRA4MAT, MED R~500)",
       "spectral_coverage": "2.8 < λ < 5µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "Our observations were all taken with the new GRA4MAT mode, to obtain the full wavelength coverage of 2.8 < λ < 5µm at medium spectral resolution in the L and M bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         107068.735,
         107068.735
        ],
        [
         59958.492,
         59958.492
        ]
       ]
      },
      {
       "targets": [
        "AH Sco",
        "KW Sgr",
        "V602 Car",
        "CK Car",
        "V460 Car"
       ],
       "facility": "VLTI/MATISSE N band",
       "spectral_coverage": "8 < λ < 13µm",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1",
        "quote": "The instrument is optimised for the L (2.8 < λ < 4.1µm), M (4.5 < λ < 5µm) and N (8 < λ < 13µm) bands."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         37474.057,
         37474.057
        ],
        [
         23060.958,
         23060.958
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper uses VLTI GRAVITY (K band), MATISSE (L, M and N bands) and archival AMBER (KW Sgr) spectro-interferometry of five RSGs, fitted with a MARCS+wind model. From the extended atmospheric (MOLsphere) layers, CO, H2O and SiO were extracted per target. No column densities or temperatures are derived for individual species, so the records carry no quantities; only the mass-loss rates and adopted model parameters are recorded as stellar parameters.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "0afb9707574cea5e6c2c27b15018af4686d2a82e5cebf6440ab7df7c78f41908",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d74abacd0f71518a7fba07ba498c36a8e8dd5ab3344e0e0feaec5eba81f1e183",
      "finished": "2026-09-30T22:15:57+00:00",
      "conversation_id": "3c96425e-6008-4c63-9457-6587d88672d0"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 15
  },
  {
   "bibcode": "2024AJ....167...94H",
   "title": "The Hidden Clumps in VY CMa Uncovered by the Atacama Large Millimeter/submillimeter Array",
   "year": 2024,
   "first_author": "Humphreys, Roberta M.",
   "second_author": "Richards, A. M. S.",
   "n_authors": 6,
   "journal": "The Astronomical Journal",
   "volume": "167",
   "page": "94",
   "doi": "10.3847/1538-3881/ad1dd7",
   "arxiv": "2401.14467",
   "citations": 15,
   "stars": [
    "vy-cma"
   ],
   "target_ids": {
    "VY CMa": "vy-cma"
   },
   "search_year": 2024,
   "control": false,
   "label": "Humphreys et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2401.14467",
   "fulltext": false,
   "by_star": {
    "vy-cma": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "VY CMa"
       ],
       "facility": "ALMA Band 6 (12CO J=2-1 cube)",
       "spectral_coverage": "12CO J=2-1, center 230.513 GHz, VLSR -58.74 to +140.63 km s-1",
       "sensitivity": "σrms 0.9 mJy per 1.27 km s-1 channel",
       "beam": "265×251 mas 11◦",
       "evidence": {
        "page": 18,
        "location": "Table A1",
        "quote": "| 12CO         |          20211216 |          230.513 | 158        | 1.27                 | -58.74 to +140.63               | 3\".4           | 265×251 11◦                    |        0.9 |"
       },
       "audit": {
        "verdict": "exact",
        "page": 18
       },
       "ghz": [
        [
         12.0,
         12.0
        ],
        [
         1.0,
         2.0
        ],
        [
         230.513,
         230.513
        ]
       ]
      },
      {
       "targets": [
        "VY CMa"
       ],
       "facility": "ALMA Band 6 (13CO J=2-1 cube)",
       "spectral_coverage": "13CO J=2-1, center 220.379 GHz, VLSR -68.58 to +121.38 km s-1",
       "sensitivity": "σrms 1.0 mJy per 1.33 km s-1 channel",
       "beam": "257×241 mas 11◦",
       "evidence": {
        "page": 18,
        "location": "Table A1",
        "quote": "| 13CO         |          20211216 |          220.379 | 144        | 1.33                 | -68.58 to +121.38               | 3\".4           | 257×241 11◦                    |        1.0 |"
       },
       "audit": {
        "verdict": "exact",
        "page": 18
       },
       "ghz": [
        [
         13.0,
         13.0
        ],
        [
         1.0,
         2.0
        ],
        [
         220.379,
         220.379
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper uses ALMA Band 6 continuum images and 12CO and 13CO J=2-1 cubes of VY CMa to study the proper motions, CO kinematics and masses of four dusty clumps, and the opaque outer CO ejecta. There are records for 12CO and 13CO only. HCN cubes are mentioned but no HCN results are given, and the 12C/13C ratios are cited from Paper I, so neither was extracted.",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6d4a0eb56ba19c1765fffa442001afb77658b1a85b979d719f613af7e10d6c26",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "089b869338d11ecbf50ffa2e418ad17d1f1bffbe3357781a7c01beb923fa1988",
      "finished": "2026-09-30T22:18:05+00:00",
      "conversation_id": "ba76a39e-3855-4523-9fa9-236802fe59a4"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 2
  },
  {
   "bibcode": "2024ApJ...971L..43R",
   "title": "PO and PN in the Envelope of VY Canis Majoris: Elucidating the Chemistry and Origin of Phosphorus",
   "year": 2024,
   "first_author": "Ravi, R.",
   "second_author": "Singh, A. P.",
   "n_authors": 6,
   "journal": "The Astrophysical Journal Letters",
   "volume": "971",
   "page": "L43",
   "doi": "10.3847/2041-8213/ad6660",
   "arxiv": null,
   "citations": 5,
   "stars": [
    "vy-cma"
   ],
   "target_ids": {
    "VY CMa": "vy-cma"
   },
   "search_year": 2024,
   "control": false,
   "label": "Ravi et al. 2024",
   "pdf_url": null,
   "fulltext": false,
   "by_star": {
    "vy-cma": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "VY CMa"
       ],
       "facility": "ALMA Band 6 (two configurations) combined with ARO SMT",
       "spectral_coverage": "216.0–269.3 GHz",
       "sensitivity": "off-source rms noise per channel <1mJy",
       "beam": "0.2\" and 1.5\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "These data are part of a set of observations covering molecular lines between 216.0 and 269.3 GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         216.0,
         269.3
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 6,
     "notes": "The paper combines ALMA Band 6 images with ARO SMT data to map PO and PN (plus NS and SiO) in the VY CMa envelope, and derives ESCAPADE non-LTE abundances for PO and PN. PN is split into two records, because the paper assigns the star-centred spherical emission (LTE chemistry) and the SW Fan/cloudlet emission (shock formation) different origins; HCN and the 12C/13C ratio are cited from Singh et al. 2023, so they are not extracted.",
     "audit_summary": {
      "exact": 6
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "4a28ed9a4a2c1993d3d678b7ee73870255deae9d98700d9bb265371a7f2e88ec",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d3e44e9f227f3a4a643e3af940708ed61c472d184df476ee77f4f17819193b4a",
      "finished": "2026-09-30T22:19:10+00:00",
      "conversation_id": "9ab60ddc-c500-4456-ae3c-7680a36a2655"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 6
  },
  {
   "bibcode": "2024ApJ...974..113A",
   "title": "CHARA Near-infrared Imaging of the Yellow Hypergiant Star ρ Cassiopeiae: Convection Cells and Circumstellar Envelope",
   "year": 2024,
   "first_author": "Anugu, Narsireddy",
   "second_author": "Baron, Fabien",
   "n_authors": 21,
   "journal": "The Astrophysical Journal",
   "volume": "974",
   "page": "113",
   "doi": "10.3847/1538-4357/ad6b2b",
   "arxiv": "2408.02756",
   "citations": 3,
   "stars": [
    "rho-cas"
   ],
   "target_ids": {
    "ρ Cas": "rho-cas"
   },
   "search_year": 2024,
   "control": false,
   "label": "Anugu et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2408.02756",
   "fulltext": false,
   "by_star": {
    "rho-cas": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "ρ Cas"
       ],
       "facility": "CHARA MYSTIC K-band (R=278)",
       "spectral_coverage": "2.00 - 2.38 µm",
       "sensitivity": "",
       "beam": "~0.6 mas",
       "evidence": {
        "page": 5,
        "location": "Sect. 2",
        "quote": "In the H-band (λ = 1.50 - 1.74 µm) and K-band (2.00 - 2.38 µm) wavelength range, it provides angular resolutions of approximately λ/2B ∼ 0.5 and 0.6 milliarcseconds (mas), respectively."
       },
       "audit": {
        "verdict": "exact",
        "page": 5
       },
       "ghz": [
        [
         125963.218,
         149896.229
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "CHARA MIRC-X (H-band) and MYSTIC (K-band) interferometric imaging of the yellow hypergiant ρ Cas. CO first-overtone bandhead emission (2.3–2.38 µm) is detected and imaged as an extended circumstellar envelope, so one CO record is extracted; the H-band continuum data carry no molecular information.",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "10f323d17dfa0731e8b67400495da2af5eb066ebe8801951ca8bbd53675de72d",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "be4e80ef4d82f74e8d23bd36b6e71548f322e262b9ca3171fdfffa0b4b01a264",
      "finished": "2026-09-30T22:20:12+00:00",
      "conversation_id": "70e25763-ceca-4173-8e84-59e02fe487dc"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 1
  },
  {
   "bibcode": "2024MNRAS.527L..88D",
   "title": "Images of Betelgeuse with VLTI/MATISSE across the Great Dimming",
   "year": 2024,
   "first_author": "Drevon, J.",
   "second_author": "Millour, F.",
   "n_authors": 37,
   "journal": "Monthly Notices of the Royal Astronomical Society",
   "volume": "527",
   "page": "L88",
   "doi": "10.1093/mnrasl/slad138",
   "arxiv": "2401.12404",
   "citations": 12,
   "stars": [
    "alf-ori"
   ],
   "target_ids": {
    "Betelgeuse": "alf-ori"
   },
   "search_year": 2024,
   "control": false,
   "label": "Drevon et al. 2024",
   "pdf_url": "https://arxiv.org/pdf/2401.12404",
   "fulltext": false,
   "by_star": {
    "alf-ori": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "Betelgeuse"
       ],
       "facility": "VLTI/MATISSE L-band (R≈500)",
       "spectral_coverage": "3.98-4.15 𝜇m",
       "sensitivity": "",
       "beam": "≈ 4 mas",
       "evidence": {
        "page": 3,
        "location": "Sect. 3",
        "quote": "Figure 1 top panel shows a comparison between the three epochs of the Betelgeuse spectrum in the 3.98-4.15 𝜇m range."
       },
       "audit": {
        "verdict": "exact",
        "page": 3
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper presents VLTI/MATISSE L-band (3.98–4.15 µm) spectro-interferometry and reconstructed images of Betelgeuse before, during and after the Great Dimming. It extracts one record: first-overtone SiO absorption in a layer above the photosphere. No column densities or temperatures are derived; the only SiO result is an optical-depth map, which is not a supported quantity kind.",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "70df17ec94d1ba5697b2913f9ed64278c7758d248a11f7cb734febbb41a64484",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "d70e4aa8c556e79fc574ec9f518dabb834d19ec8817c4847a89e6f1d53450596",
      "finished": "2026-09-30T22:20:10+00:00",
      "conversation_id": "617eccee-64b0-4bfc-a3c5-72b1164fbc3e"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 1
  },
  {
   "bibcode": "2025A&A...698A.179D",
   "title": "The circumstellar environment around the extreme Galactic red supergiant NML Cygni: Dense, dusty, and asymmetric",
   "year": 2025,
   "first_author": "De Beck, E.",
   "second_author": "Andrews, H.",
   "n_authors": 4,
   "journal": "Astronomy and Astrophysics",
   "volume": "698",
   "page": "A179",
   "doi": "10.1051/0004-6361/202554748",
   "arxiv": "2505.02643",
   "citations": 8,
   "stars": [
    "nml-cyg"
   ],
   "target_ids": {
    "NML Cyg": "nml-cyg"
   },
   "search_year": 2025,
   "control": false,
   "label": "De Beck et al. 2025",
   "pdf_url": "https://arxiv.org/pdf/2505.02643",
   "fulltext": true,
   "by_star": {
    "nml-cyg": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "NML Cyg"
       ],
       "facility": "NOEMA 1.3 mm (lower sideband)",
       "spectral_coverage": "214.4 - 222.6GHz",
       "sensitivity": "2mJy at 3kms -1 resolution (0.4\" aperture)",
       "beam": "420 × 310 mas",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "The observations were obtained with a local oscillator frequency of 226.013GHz resulting in measurements of the lower sideband (LSB) at 214.4 - 222.6GHz"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         214.4,
         222.6
        ]
       ]
      },
      {
       "targets": [
        "NML Cyg"
       ],
       "facility": "NOEMA 1.3 mm (upper sideband)",
       "spectral_coverage": "229.6 - 237.8 GHz",
       "sensitivity": "2mJy at 3kms -1 resolution (0.4\" aperture)",
       "beam": "384 × 274 mas",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "the upper sideband (USB) at 229.6 - 237.8 GHz. Both LSB and USB were observed at a spectral resolution of 2MHz, corresponding to a velocity resolution of ∼3 km s -1 ."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": [
        [
         229.6,
         237.8
        ]
       ]
      },
      {
       "targets": [
        "NML Cyg"
       ],
       "facility": "IRAM 30m OTF map (short spacings)",
       "spectral_coverage": "CO, 13CO, SO2, and SO lines",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "To provide additional information on large-scale extended structure for the CO, 13 CO, SO2, and SO lines, short-spacing observations from the IRAM 30m telescope using an on-thefly map were combined with the NOEMA observations"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 25,
     "notes": "NOEMA 1.3 mm observations (LSB 214.4–222.6 GHz, USB 229.6–237.8 GHz), with IRAM 30m short spacings for CO, 13CO, SO and SO2, of the RSG NML Cyg. The paper maps CO, SiO, SO, SO2 and H2S; the other identified species are taken from the line labels of Fig. A.1. The paper derives no column densities for any species; only an assumed CO abundance is recorded.",
     "audit_summary": {
      "exact": 25
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "db0c42677908ae0306da22a3ec5e52490189facaeb3f7668f0cd7a5fd488df2b",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "e2ec51cf2f417b0c82f784ee9057007fd6dbd0d61a8ec803602083f1733b2177",
      "finished": "2026-09-30T22:00:04+00:00",
      "conversation_id": "437331ed-5d5b-4bd4-b86d-2569c5622b6a"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 25
  },
  {
   "bibcode": "2025A&A...700L..11S",
   "title": "Stephenson 2 DFK 52: Discovery of an exotic red supergiant in the massive stellar cluster RSGC2",
   "year": 2025,
   "first_author": "Siebert, M. A.",
   "second_author": "De Beck, E.",
   "n_authors": 4,
   "journal": "Astronomy and Astrophysics",
   "volume": "700",
   "page": "L11",
   "doi": "10.1051/0004-6361/202555975",
   "arxiv": "2507.11609",
   "citations": 1,
   "stars": [
    "stephenson-2-dfk-52"
   ],
   "target_ids": {
    "DFK 52": "stephenson-2-dfk-52"
   },
   "search_year": 2025,
   "control": false,
   "label": "Siebert et al. 2025",
   "pdf_url": "https://arxiv.org/pdf/2507.11609",
   "fulltext": true,
   "by_star": {
    "stephenson-2-dfk-52": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "DFK 52"
       ],
       "facility": "ALMA 12m array Band 6",
       "spectral_coverage": "214 - 233GHz",
       "sensitivity": "1mJy/beam for spectral line data",
       "beam": "0.35\"",
       "evidence": {
        "page": 1,
        "location": "Sect. 2",
        "quote": "Four spectral windows were positioned in the 214 - 233GHz range targeting 12 CO J = 2 - 1 at 230.538GHz and SiO J = 5 - 4 at 215.596GHz."
       },
       "audit": {
        "verdict": "exact",
        "page": 1
       },
       "ghz": [
        [
         214.0,
         233.0
        ]
       ]
      },
      {
       "targets": [
        "DFK 52"
       ],
       "facility": "ALMA ACA Band 6",
       "spectral_coverage": "214 - 233GHz (same as 12m data) plus 13CO J = 2 - 1 at 220.399GHz",
       "sensitivity": "1mJy/beam for spectral line data",
       "beam": "",
       "evidence": {
        "page": 1,
        "location": "Sect. 2",
        "quote": "The spectral set-up for the ACA matches the resolution and line coverage of the 12m data, with the addition of the 13 CO J = 2 - 1 transition at 220.399GHz."
       },
       "audit": {
        "verdict": "exact",
        "page": 1
       },
       "ghz": [
        [
         214.0,
         233.0
        ],
        [
         12.0,
         12.0
        ],
        [
         13.0,
         13.0
        ],
        [
         1.0,
         2.0
        ],
        [
         220.399,
         220.399
        ]
       ]
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "ALMA 12m and ACA Band 6 observations of the red supergiant DFK 52 in RSGC2 detect circumstellar 12CO J=2-1, 13CO J=2-1 and SiO J=5-4. The 12CO emission is modelled with LIME as a detached equatorial component plus a slow spherical wind. Records were extracted for all three species; ISM-contaminated CO channels were excluded by the authors.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "5afe1829bfbf0d3742bd0433be03f91dfcf6abe1e7a53910a8060e7d2ff2254a",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "1fc4c8e057a1e6779047d55580bae13d8107d8c1a739a4b9284bcd784ac7a3d2",
      "finished": "2026-09-30T21:59:27+00:00",
      "conversation_id": "6774342e-5b48-4c2f-b1cc-c4d9cac53e71"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 3
  },
  {
   "bibcode": "2025MNRAS.540L..28K",
   "title": "HD 144812: a transition-phase massive star in a binary system",
   "year": 2025,
   "first_author": "Kourniotis, Michalis",
   "second_author": "Kraus, Michaela",
   "n_authors": 4,
   "journal": "Monthly Notices of the Royal Astronomical Society",
   "volume": "540",
   "page": "L28",
   "doi": "10.1093/mnrasl/slaf028",
   "arxiv": "2503.19961",
   "citations": 4,
   "stars": [
    "hd-144812"
   ],
   "target_ids": {
    "HD 144812": "hd-144812"
   },
   "search_year": 2025,
   "control": false,
   "label": "Kourniotis et al. 2025",
   "pdf_url": "https://arxiv.org/pdf/2503.19961",
   "fulltext": true,
   "by_star": {
    "hd-144812": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "HD 144812"
       ],
       "facility": "Gemini South IGRINS (H and K band)",
       "spectral_coverage": "1.45 - 2.45 𝜇m",
       "sensitivity": "mean S/N 150",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "The instrument delivers high-resolution (R∼45000) echelle spectra over the 𝐻- and 𝐾-band (1.45 - 2.45 𝜇m)."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper uses Gemini-South/IGRINS H- and K-band spectroscopy of the yellow supergiant HD 144812 and detects first-overtone 12CO and 13CO band-head emission, which an LTE disk/ring model fits with T_CO = 3500 K, N_CO = 8e20 cm^-2 and 12C/13C = 2.5. There are two records, one for 12CO and one for 13CO; atomic lines were not extracted.",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "b5a046816cd3d5cba58eaeb4d77c43a783d386d968b287deadb4bfc65be748cd",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "75e7913e0eea8eb852a35ec10de4342731a3f97c2b7e9bae1710cf4b18a8dcd0",
      "finished": "2026-09-30T21:58:49+00:00",
      "conversation_id": "7594cd45-14f6-491f-9ccf-b486dd7c9f96"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 2
  },
  {
   "bibcode": "2025MNRAS.541.4049K",
   "title": "Near-infrared characterization of evolved massive stars in M31 and M33",
   "year": 2025,
   "first_author": "Kraus, Michaela",
   "second_author": "Arias, María Laura",
   "n_authors": 6,
   "journal": "Monthly Notices of the Royal Astronomical Society",
   "volume": "541",
   "page": "4049",
   "doi": "10.1093/mnras/staf1240",
   "arxiv": "2507.19249",
   "citations": 1,
   "stars": [
    "ba-1-558",
    "wb92a-895",
    "lggs-j004229-87+410551-8",
    "ba-1-621"
   ],
   "target_ids": {
    "J004320.97+414039.6": "ba-1-558",
    "J004621.08+421308.2": "wb92a-895",
    "J004229.87+410551.8": "lggs-j004229-87+410551-8",
    "J004415.00+420156.2": "ba-1-621"
   },
   "search_year": 2025,
   "control": false,
   "label": "Kraus et al. 2025",
   "pdf_url": "https://arxiv.org/pdf/2507.19249",
   "fulltext": true,
   "by_star": {
    "ba-1-558": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "J004320.97+414039.6",
        "J004621.08+421308.2",
        "J004229.87+410551.8",
        "J004415.00+420156.2"
       ],
       "facility": "Gemini North GNIRS K-band (R~5900)",
       "spectral_coverage": "2.2 𝜇m - 2.4 𝜇m",
       "sensitivity": "S/N 16-90 depending on target",
       "beam": "slit width 0.3\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "the 111 l/mm grating centred at 2.3 𝜇m for a wavelength coverage of 2.2 𝜇m - 2.4 𝜇m"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper presents GNIRS K-band spectra (2.2–2.4 µm) of six evolved massive stars in M31 and M33. It detects CO band emission from circumstellar rings around two B[e]SGs in M31 and models it in LTE (temperature, column density, 12CO/13CO), so records were extracted for these two stars. It also reports that CO emission is absent in J004229.87+410551.8 and J004415.00+420156.2, which gives two non-detection records. The CO absorption in J013242.26+302114.1 is photospheric (from a red supergiant) and was not extracted.",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6802cc5384ee17c5c4aa1db6bd931ca9f8bc417e4f9987563980bd529b248d8e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "06291ec75c421bcb441dc036295ec2d12176e9f5200b4adc68e89ad55ac77848",
      "finished": "2026-09-30T21:59:45+00:00",
      "conversation_id": "ff195ded-23bb-4831-99bc-0b521da7f205"
     }
    },
    "wb92a-895": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "J004320.97+414039.6",
        "J004621.08+421308.2",
        "J004229.87+410551.8",
        "J004415.00+420156.2"
       ],
       "facility": "Gemini North GNIRS K-band (R~5900)",
       "spectral_coverage": "2.2 𝜇m - 2.4 𝜇m",
       "sensitivity": "S/N 16-90 depending on target",
       "beam": "slit width 0.3\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "the 111 l/mm grating centred at 2.3 𝜇m for a wavelength coverage of 2.2 𝜇m - 2.4 𝜇m"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 2,
     "notes": "The paper presents GNIRS K-band spectra (2.2–2.4 µm) of six evolved massive stars in M31 and M33. It detects CO band emission from circumstellar rings around two B[e]SGs in M31 and models it in LTE (temperature, column density, 12CO/13CO), so records were extracted for these two stars. It also reports that CO emission is absent in J004229.87+410551.8 and J004415.00+420156.2, which gives two non-detection records. The CO absorption in J013242.26+302114.1 is photospheric (from a red supergiant) and was not extracted.",
     "audit_summary": {
      "exact": 2
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6802cc5384ee17c5c4aa1db6bd931ca9f8bc417e4f9987563980bd529b248d8e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "06291ec75c421bcb441dc036295ec2d12176e9f5200b4adc68e89ad55ac77848",
      "finished": "2026-09-30T21:59:45+00:00",
      "conversation_id": "ff195ded-23bb-4831-99bc-0b521da7f205"
     }
    },
    "lggs-j004229-87+410551-8": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "J004320.97+414039.6",
        "J004621.08+421308.2",
        "J004229.87+410551.8",
        "J004415.00+420156.2"
       ],
       "facility": "Gemini North GNIRS K-band (R~5900)",
       "spectral_coverage": "2.2 𝜇m - 2.4 𝜇m",
       "sensitivity": "S/N 16-90 depending on target",
       "beam": "slit width 0.3\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "the 111 l/mm grating centred at 2.3 𝜇m for a wavelength coverage of 2.2 𝜇m - 2.4 𝜇m"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper presents GNIRS K-band spectra (2.2–2.4 µm) of six evolved massive stars in M31 and M33. It detects CO band emission from circumstellar rings around two B[e]SGs in M31 and models it in LTE (temperature, column density, 12CO/13CO), so records were extracted for these two stars. It also reports that CO emission is absent in J004229.87+410551.8 and J004415.00+420156.2, which gives two non-detection records. The CO absorption in J013242.26+302114.1 is photospheric (from a red supergiant) and was not extracted.",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6802cc5384ee17c5c4aa1db6bd931ca9f8bc417e4f9987563980bd529b248d8e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "06291ec75c421bcb441dc036295ec2d12176e9f5200b4adc68e89ad55ac77848",
      "finished": "2026-09-30T21:59:45+00:00",
      "conversation_id": "ff195ded-23bb-4831-99bc-0b521da7f205"
     }
    },
    "ba-1-621": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "J004320.97+414039.6",
        "J004621.08+421308.2",
        "J004229.87+410551.8",
        "J004415.00+420156.2"
       ],
       "facility": "Gemini North GNIRS K-band (R~5900)",
       "spectral_coverage": "2.2 𝜇m - 2.4 𝜇m",
       "sensitivity": "S/N 16-90 depending on target",
       "beam": "slit width 0.3\"",
       "evidence": {
        "page": 2,
        "location": "Sect. 2",
        "quote": "the 111 l/mm grating centred at 2.3 𝜇m for a wavelength coverage of 2.2 𝜇m - 2.4 𝜇m"
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 1,
     "notes": "The paper presents GNIRS K-band spectra (2.2–2.4 µm) of six evolved massive stars in M31 and M33. It detects CO band emission from circumstellar rings around two B[e]SGs in M31 and models it in LTE (temperature, column density, 12CO/13CO), so records were extracted for these two stars. It also reports that CO emission is absent in J004229.87+410551.8 and J004415.00+420156.2, which gives two non-detection records. The CO absorption in J013242.26+302114.1 is photospheric (from a red supergiant) and was not extracted.",
     "audit_summary": {
      "exact": 1
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6802cc5384ee17c5c4aa1db6bd931ca9f8bc417e4f9987563980bd529b248d8e",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "06291ec75c421bcb441dc036295ec2d12176e9f5200b4adc68e89ad55ac77848",
      "finished": "2026-09-30T21:59:45+00:00",
      "conversation_id": "ff195ded-23bb-4831-99bc-0b521da7f205"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 6
  },
  {
   "bibcode": "2025MNRAS.543.3214A",
   "title": "Discovery of fullerenes in the shell of candidate luminous blue variable WRAY 16-232",
   "year": 2025,
   "first_author": "Arun, R.",
   "second_author": "Prasoon, S. A.",
   "n_authors": 8,
   "journal": "Monthly Notices of the Royal Astronomical Society",
   "volume": "543",
   "page": "3214",
   "doi": "10.1093/mnras/staf1676",
   "arxiv": "2509.23264",
   "citations": 1,
   "stars": [
    "wray-16-232"
   ],
   "target_ids": {
    "WRAY 16-232": "wray-16-232"
   },
   "search_year": 2025,
   "control": false,
   "label": "Arun et al. 2025",
   "pdf_url": "https://arxiv.org/pdf/2509.23264",
   "fulltext": true,
   "by_star": {
    "wray-16-232": {
     "status": "done",
     "observations": [
      {
       "targets": [
        "WRAY 16-232"
       ],
       "facility": "Spitzer IRS low-resolution (SL+LL)",
       "spectral_coverage": "7.8-35 𝜇m",
       "sensitivity": "",
       "beam": "",
       "evidence": {
        "page": 2,
        "location": "Sect. 2.1.2",
        "quote": "The spectra were acquired using the low-resolution (LR) mode of the IRS instrument, covering the wavelength range of 7.8-35 𝜇m."
       },
       "audit": {
        "verdict": "exact",
        "page": 2
       },
       "ghz": []
      }
     ],
     "has_coverage": true,
     "n_records": 3,
     "notes": "The paper reanalyses archival Spitzer IRS low-resolution spectra at three pointings (centre, north and south envelope) of the cLBV WRAY 16-232. It reports C60 and PAH emission in the envelope and H2 pure rotational lines at all pointings. The SALT optical spectra contain only atomic lines and DIBs, so no records were taken from them.",
     "audit_summary": {
      "exact": 3
     },
     "provenance": {
      "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default",
      "model": "claude-opus-5-5",
      "prompt_sha256": "6f6426f25bd319d196595aa01f6613b755ea86f0fb242f8cc31d6f8336bd9fee",
      "prompt_template_sha256": "61a1fb10114c46ed0444bda6ca71a790972427ee4a36a3edcc297f093689fbb6",
      "schema_sha256": "49f76940d335069c28923676d273f1e9c76a79f7a4b042bd1750ba37cf90a0b1",
      "source_sha256": "b3bf848afa0c9bb81d0a4438c5388ff20eee50e5dc5499e25c5b9f96567052ee",
      "finished": "2026-09-30T22:00:07+00:00",
      "conversation_id": "8c3d9684-19ea-4a99-a834-40fab2b3f182"
     }
    }
   },
   "extraction_status": "done",
   "n_records": 3
  }
 ],
 "records": [
  {
   "id": "2024A&A...681A..17D#f01#1",
   "star": "f01",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "stellar wind, extent <~1\"",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "2.0e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 5,
      "location": "Table 1",
      "quote": "2.0(e)"
     }
    },
    {
     "kind": "abundance",
     "value": "8.9e-5",
     "error": "",
     "limit": "none",
     "unit": "relative to H",
     "method": "assumed: all photospheric carbon locked in CO",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "this yields a CO fractional abundance of 8.9×10-5"
     }
    }
   ],
   "first_detection_claim": true,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "For five RSGs (F01, F02, F03, F04, and F13), the CO(21) line emission was detected, with a spatial extent <∼1′′ (see App. C)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "2.0e-6",
      "tokens": [
       "2.0"
      ],
      "quote": {
       "verdict": "not_found",
       "page": 5,
       "note": "quote too short"
      },
      "in_quote": true
     },
     {
      "value": "8.9e-5",
      "tokens": [
       "8.9"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f01#2",
   "star": "f01",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "compact, at stellar position",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "For the five sources in RSGC1 detected in the continuum and in CO v=0 J=2-1 emission, bright SiO v=3 J=5-4 line emission (at 212.582GHz) is present as well."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f02#1",
   "star": "f02",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "stellar wind, extent <~1\"",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "1.8e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "range between 1.8-42×10-6 M⊙/yr"
     }
    },
    {
     "kind": "abundance",
     "value": "8.9e-5",
     "error": "",
     "limit": "none",
     "unit": "relative to H",
     "method": "assumed: all photospheric carbon locked in CO",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "this yields a CO fractional abundance of 8.9×10-5"
     }
    }
   ],
   "first_detection_claim": true,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "For five RSGs (F01, F02, F03, F04, and F13), the CO(21) line emission was detected, with a spatial extent <∼1′′ (see App. C)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "1.8e-6",
      "tokens": [
       "1.8"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "8.9e-5",
      "tokens": [
       "8.9"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f02#2",
   "star": "f02",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "compact, at stellar position",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "For the five sources in RSGC1 detected in the continuum and in CO v=0 J=2-1 emission, bright SiO v=3 J=5-4 line emission (at 212.582GHz) is present as well."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f03#1",
   "star": "f03",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "stellar wind, spatially resolved",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "3.2e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 23,
      "location": "App. C",
      "quote": "˙MCO of 3.2×10-6 M⊙/yr"
     }
    },
    {
     "kind": "abundance",
     "value": "8.9e-5",
     "error": "",
     "limit": "none",
     "unit": "relative to H",
     "method": "assumed: all photospheric carbon locked in CO",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "this yields a CO fractional abundance of 8.9×10-5"
     }
    }
   ],
   "first_detection_claim": true,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "For five RSGs (F01, F02, F03, F04, and F13), the CO(21) line emission was detected, with a spatial extent <∼1′′ (see App. C)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "3.2e-6",
      "tokens": [
       "3.2"
      ],
      "quote": {
       "verdict": "exact",
       "page": 23
      },
      "in_quote": true
     },
     {
      "value": "8.9e-5",
      "tokens": [
       "8.9"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f03#2",
   "star": "f03",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "compact, at stellar position",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "For the five sources in RSGC1 detected in the continuum and in CO v=0 J=2-1 emission, bright SiO v=3 J=5-4 line emission (at 212.582GHz) is present as well."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f04#1",
   "star": "f04",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "stellar wind, spatially resolved",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "4.0e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 5,
      "location": "Table 1",
      "quote": "| 4.0                                     | -"
     }
    },
    {
     "kind": "abundance",
     "value": "8.9e-5",
     "error": "",
     "limit": "none",
     "unit": "relative to H",
     "method": "assumed: all photospheric carbon locked in CO",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "this yields a CO fractional abundance of 8.9×10-5"
     }
    }
   ],
   "first_detection_claim": true,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "For five RSGs (F01, F02, F03, F04, and F13), the CO(21) line emission was detected, with a spatial extent <∼1′′ (see App. C)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "4.0e-6",
      "tokens": [
       "4.0"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     },
     {
      "value": "8.9e-5",
      "tokens": [
       "8.9"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f04#2",
   "star": "f04",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "compact, at stellar position",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "For the five sources in RSGC1 detected in the continuum and in CO v=0 J=2-1 emission, bright SiO v=3 J=5-4 line emission (at 212.582GHz) is present as well."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f13#1",
   "star": "f13",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "stellar wind, extent <~1\"",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "42e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "range between 1.8-42×10-6 M⊙/yr"
     }
    },
    {
     "kind": "abundance",
     "value": "8.9e-5",
     "error": "",
     "limit": "none",
     "unit": "relative to H",
     "method": "assumed: all photospheric carbon locked in CO",
     "evidence": {
      "page": 4,
      "location": "Sect. 3.1",
      "quote": "this yields a CO fractional abundance of 8.9×10-5"
     }
    }
   ],
   "first_detection_claim": true,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "For five RSGs (F01, F02, F03, F04, and F13), the CO(21) line emission was detected, with a spatial extent <∼1′′ (see App. C)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "42e-6",
      "tokens": [
       "42"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "8.9e-5",
      "tokens": [
       "8.9"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f13#2",
   "star": "f13",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "compact, at stellar position",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "For the five sources in RSGC1 detected in the continuum and in CO v=0 J=2-1 emission, bright SiO v=3 J=5-4 line emission (at 212.582GHz) is present as well."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f05#1",
   "star": "f05",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f05#2",
   "star": "f05",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f06#1",
   "star": "f06",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f06#2",
   "star": "f06",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f07#1",
   "star": "f07",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f07#2",
   "star": "f07",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f08#1",
   "star": "f08",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f08#2",
   "star": "f08",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f09#1",
   "star": "f09",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f09#2",
   "star": "f09",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f10#1",
   "star": "f10",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f10#2",
   "star": "f10",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f11#1",
   "star": "f11",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f11#2",
   "star": "f11",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f12#1",
   "star": "f12",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f12#2",
   "star": "f12",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f14#1",
   "star": "f14",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "other",
     "value": "7e-7",
     "error": "",
     "limit": "upper",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "from CO(2-1) non-detection, rms ~1.7 mJy/beam",
     "evidence": {
      "page": 5,
      "location": "Sect. 3.1",
      "quote": "an upper limit on the mass-loss rate of ∼7×10-7 M⊙/yr is derived"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "7e-7",
      "tokens": [
       "7"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f14#2",
   "star": "f14",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f15#1",
   "star": "f15",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=0 J=2-1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Ten sources (F05, F06, F07, F08, F09, F10, F11, F12, F14, F15) remain undetected at a CO(2-1) rms noise value of ∼1.7mJy/beam."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#f15#2",
   "star": "f15",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "v=3 J=5-4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "App. B",
    "quote": "No other sources showed either line or had significant continuum detections."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#alf-ori#1",
   "star": "alf-ori",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J=2-1",
    "J=3-2",
    "J=4-3"
   ],
   "region": "dominant smooth outflow (clumps not modelled)",
   "facility": "JCMT",
   "quantities": [
    {
     "kind": "other",
     "value": "0.4e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer, Rout 800 R*",
     "evidence": {
      "page": 28,
      "location": "Table G.1 note (j)",
      "quote": "changes the retrieved ˙MCO from 0.4×10-6 M⊙/yr to 0.5×10-6 M⊙/yr"
     }
    },
    {
     "kind": "other",
     "value": "297",
     "error": "",
     "limit": "none",
     "unit": "gas-to-dust ratio",
     "method": "Ṁ_CO compared with Ṁ_SED (Verhoelst et al. 2009), scaled for distance and wind speed",
     "evidence": {
      "page": 27,
      "location": "App. G",
      "quote": "we derive a gas-to-dust ratio of 297, 544, 226, and 18 for α Ori, µ Cep, VX Sgr, and VY CMa, respectively"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 27,
    "location": "App. G",
    "quote": "In particular, we analyse the James Clerk Maxwell Telescope (JCMT) data of α Ori, µ Cep, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 27
    },
    "values": [
     {
      "value": "0.4e-6",
      "tokens": [
       "0.4"
      ],
      "quote": {
       "verdict": "exact",
       "page": 28
      },
      "in_quote": true
     },
     {
      "value": "297",
      "tokens": [
       "297"
      ],
      "quote": {
       "verdict": "exact",
       "page": 27
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#mu-cep#1",
   "star": "mu-cep",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J=2-1",
    "J=3-2",
    "J=4-3"
   ],
   "region": "dominant smooth outflow (clumps not modelled)",
   "facility": "JCMT",
   "quantities": [
    {
     "kind": "other",
     "value": "3e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer, D=790 pc",
     "evidence": {
      "page": 28,
      "location": "Table G.1 note (i)",
      "quote": "the retrieved ˙MCO changes from 3×10-6 to"
     }
    },
    {
     "kind": "other",
     "value": "544",
     "error": "",
     "limit": "none",
     "unit": "gas-to-dust ratio",
     "method": "Ṁ_CO compared with Ṁ_SED (Verhoelst et al. 2009), scaled for distance and wind speed",
     "evidence": {
      "page": 27,
      "location": "App. G",
      "quote": "we derive a gas-to-dust ratio of 297, 544, 226, and 18 for α Ori, µ Cep, VX Sgr, and VY CMa, respectively"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 27,
    "location": "App. G",
    "quote": "In particular, we analyse the James Clerk Maxwell Telescope (JCMT) data of α Ori, µ Cep, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 27
    },
    "values": [
     {
      "value": "3e-6",
      "tokens": [
       "3"
      ],
      "quote": {
       "verdict": "exact",
       "page": 28
      },
      "in_quote": true
     },
     {
      "value": "544",
      "tokens": [
       "544"
      ],
      "quote": {
       "verdict": "exact",
       "page": 27
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..17D#vx-sgr#1",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..17D",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J=2-1",
    "J=3-2",
    "J=4-3"
   ],
   "region": "dominant smooth outflow (clumps not modelled)",
   "facility": "JCMT",
   "quantities": [
    {
     "kind": "other",
     "value": "25e-6",
     "error": "",
     "limit": "none",
     "unit": "M_sun/yr (gas mass-loss rate)",
     "method": "GASTRONOOM non-LTE radiative transfer",
     "evidence": {
      "page": 28,
      "location": "Table G.1",
      "quote": "| VX Sgr | 5.01(b)"
     }
    },
    {
     "kind": "other",
     "value": "226",
     "error": "",
     "limit": "none",
     "unit": "gas-to-dust ratio",
     "method": "Ṁ_CO compared with Ṁ_SED (Liu et al. 2017), scaled for distance and wind speed",
     "evidence": {
      "page": 27,
      "location": "App. G",
      "quote": "we derive a gas-to-dust ratio of 297, 544, 226, and 18 for α Ori, µ Cep, VX Sgr, and VY CMa, respectively"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 27,
    "location": "App. G",
    "quote": "In particular, we analyse the James Clerk Maxwell Telescope (JCMT) data of α Ori, µ Cep, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 27
    },
    "values": [
     {
      "value": "25e-6",
      "tokens": [
       "25"
      ],
      "quote": {
       "verdict": "exact",
       "page": 28
      },
      "in_quote": false
     },
     {
      "value": "226",
      "tokens": [
       "226"
      ],
      "quote": {
       "verdict": "exact",
       "page": 27
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#1",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Beyond the molecules seen in all sources (CO, SiO, HCN) these two sources only contain a single H2O line each and KW Sgr exhibits two SO lines."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#2",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "13 CO is detected in all sources except SV Aqr, and H 13 CN is detected in all sources except SV Aqr, U Del, and V PsA."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#3",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "HCN",
   "species_raw": "HCN",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Beyond the molecules seen in all sources (CO, SiO, HCN) these two sources only contain a single H2O line each and KW Sgr exhibits two SO lines."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#4",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H13CN",
   "species_raw": "H13CN",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "13 CO is detected in all sources except SV Aqr, and H 13 CN is detected in all sources except SV Aqr, U Del, and V PsA."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#5",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "All sources show vibrationally excited (up to � = 4) lines of SiO except the line-poor KW Sgr (up to � = 2)"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#6",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "29SiO",
   "species_raw": "29SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#7",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "30SiO",
   "species_raw": "30SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#8",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Beyond the molecules seen in all sources (CO, SiO, HCN) these two sources only contain a single H2O line each and KW Sgr exhibits two SO lines."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#9",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO",
   "species_raw": "SO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "NJ = 55 - 44",
    "NJ = 65 - 54"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 13,
    "location": "Sect. 3.4",
    "quote": "The line-poor RSG KW Sgr was detected in SO but not in SO2."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 13
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#10",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO2",
   "species_raw": "SO2",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 13,
    "location": "Sect. 3.4",
    "quote": "The line-poor RSG KW Sgr was detected in SO but not in SO2."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 13
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#11",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "PO",
   "species_raw": "PO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "C17O",
    "AlCl"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "Conversely, the six sources with no detected PO transitions - KW Sgr, π 1 Gru, SV Aqr, U Del, V PsA, and W Aql - also show the fewest detected H2O lines."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#12",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "NaCl",
   "species_raw": "NaCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Specifically the chlorine-bearing molecules KCl and NaCl are found only in IRC+10011, IRC-10529, and GY Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#kw-sgr#13",
   "star": "kw-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "KCl",
   "species_raw": "KCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Specifically the chlorine-bearing molecules KCl and NaCl are found only in IRC+10011, IRC-10529, and GY Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#1",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Sect. 3.2",
    "quote": "For example, in CO the smallest rmax of 29 R⋆ in the line-poor RSG KW Sgr is much smaller than the next smallest value of 530 R⋆ in AH Sco."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#2",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "all four sources show their 13 C isotopologues and the CO � = 1 transition"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#3",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "HCN",
   "species_raw": "HCN",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v2=0",
    "v2=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "Vibrationally excited HCN is detected in six sources: IRC+10011, π 1 Gru, R Hya, W Aql, and the RSGs AH Sco and VX Sgr, four of which also show vibrationally excited H 13 CN."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#4",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H13CN",
   "species_raw": "H13CN",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "13 CO is detected in all sources except SV Aqr, and H 13 CN is detected in all sources except SV Aqr, U Del, and V PsA."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#5",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2 J=5-4",
    "v=3",
    "v=4"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Table 2",
    "quote": "| AH Sco   | SiO � = 2 J = 5 - 4 |    214.089 | high       | 0.04             |        1.103 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#6",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "29SiO",
   "species_raw": "29SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#7",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "30SiO",
   "species_raw": "30SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#8",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SiS",
   "species_raw": "SiS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Fig. 1",
    "quote": "| AH Sco    | 1.0e-05 |    3 |     6 |     5 |    1 |     1 |     0 |      0 |     1 |      1 |     3 |   11 |    63 |     6 |    4 |     6 |    2 |    12 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#9",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "CS",
   "species_raw": "CS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Fig. 1",
    "quote": "| AH Sco    | 1.0e-05 |    3 |     6 |     5 |    1 |     1 |     0 |      0 |     1 |      1 |     3 |   11 |    63 |     6 |    4 |     6 |    2 |    12 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#10",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlF",
   "species_raw": "AlF",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "AlF is detected in 7/17 sources - GY Aql, IRC+10011, IRC-10529, U Her, W Aql, and the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#11",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H2S",
   "species_raw": "H2S",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "H2S has one detected transition, in 5/17 sources: AH Sco, GY Aql, IRC+10011, IRC-10529, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#12",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlOH",
   "species_raw": "AlOH",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "AlOH has two � = 0 transitions, and is detected in 5/17 sources: AH Sco, GY Aql, IRC+10011, U Her, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#13",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlO",
   "species_raw": "AlO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "AlO is detected in 9/17 sources of which four also show vibrationally excited transitions: R Aql, U Her, and the RSGs AH Sco and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#14",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO",
   "species_raw": "SO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 NJ = 55 - 44",
    "v=0 NJ = 65 - 54",
    "v=1 NJ = 67 - 56"
   ],
   "region": "centralized distribution",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 15,
    "location": "Sect. 3.4.2",
    "quote": "The two red supergiants, VX Sgr and AH Sco, are detected in seven and six SO transitions, respectively, out of the seven total detected in ATOMIUM."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 15
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#15",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "34SO",
   "species_raw": "34SO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "Three of these sources - AH Sco, U Her, and VX Sgr - are seen in both SO isotopologues and its � = 1 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#16",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "33SO",
   "species_raw": "33SO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "Three of these sources - AH Sco, U Her, and VX Sgr - are seen in both SO isotopologues and its � = 1 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#17",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO2",
   "species_raw": "SO2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 JKa,Kc = 140,14 - 131,13",
    "v2=1",
    "v2=2 (tentative)"
   ],
   "region": "centralized distribution",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "SO2 in the high-energy vibrationally excited �2 = 2 and �1 = 1 transitions, detected in the RSGs AH Sco and VX Sgr, respectively."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#18",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "34SO2",
   "species_raw": "34SO2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "Six of these sources have detections of both 34 SO2 and vibrationally excited SO2: AH Sco, R Aql, R Hya, RW Sco, U Her, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#19",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "H2O is detected in all the sources in our sample except the two S-type stars, in several high-lying rotational transitions with lower state energy levels above ∼3900 K, including high vibrational energy states."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#20",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "PO",
   "species_raw": "PO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "PO in the vibrationally excited � = 1 transition, detected in the RSG AH Sco and the AGB stars IRC+10011, IRC10529, R Hya, and S Pav."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#21",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "TiO",
   "species_raw": "TiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "TiO is detected in 7/17 sources, with vibrationally excited transitions detected in three sources: R Hya, and the RSGs AH Sco and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#22",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "OH",
   "species_raw": "OH",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Fig. 1",
    "quote": "| AH Sco    | 1.0e-05 |    3 |     6 |     5 |    1 |     1 |     0 |      0 |     1 |      1 |     3 |   11 |    63 |     6 |    4 |     6 |    2 |    12 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#23",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "NaCl",
   "species_raw": "NaCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "It is perhaps unexpected that the chlorides are missing in the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#24",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "KCl",
   "species_raw": "KCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "It is perhaps unexpected that the chlorides are missing in the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#25",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "NS",
   "species_raw": "NS",
   "variant": "",
   "status": "tentative",
   "transitions": [
    "v=0 J = 11/2 - 9/2, Ω = 1/2, F = 13/2 - 11/2 f",
    "J = 11/2 - 9/2, Ω = 1/2, F = 11/2 - 9/2 f"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 16,
    "location": "Sect. 3.6",
    "quote": "U253.973, seen in AH Sco, IRC-10529, and VX Sgr, is possibly due to NS"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 16
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#26",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "C17O",
   "species_raw": "C17O",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "C 17 O is only detected in two sources: IRC-10529 and W Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#ah-sco#27",
   "star": "ah-sco",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlCl",
   "species_raw": "AlCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Furthermore, another chlorinebearing molecule, AlCl, is only found in the S-type star W Aql"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#1",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "all four sources show their 13 C isotopologues and the CO � = 1 transition"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#2",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "13 CO is detected in all sources except SV Aqr, and H 13 CN is detected in all sources except SV Aqr, U Del, and V PsA."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#3",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "HCN",
   "species_raw": "HCN",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v2=0",
    "v2=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "Vibrationally excited HCN is detected in six sources: IRC+10011, π 1 Gru, R Hya, W Aql, and the RSGs AH Sco and VX Sgr, four of which also show vibrationally excited H 13 CN."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#4",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H13CN",
   "species_raw": "H13CN",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "13 CO is detected in all sources except SV Aqr, and H 13 CN is detected in all sources except SV Aqr, U Del, and V PsA."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#5",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#6",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "29SiO",
   "species_raw": "29SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#7",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "30SiO",
   "species_raw": "30SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "SiO is detected in all sources: the main isotopologue in � = 0 and � = 1 and both 29 SiO and 30 SiO in a � = 0 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#8",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SiS",
   "species_raw": "SiS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Fig. 1",
    "quote": "| VX Sgr    | 6.0e-05 |    3 |     6 |     9 |    2 |     1 |     0 |      0 |     1 |      2 |     4 |   12 |    66 |     7 |    2 |     7 |    4 |    11 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#9",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "29SiS",
   "species_raw": "29SiS",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [
    {
     "kind": "isotopic_ratio",
     "value": "4",
     "error": "± 1",
     "limit": "none",
     "unit": "29Si/30Si (29SiS/30SiS)",
     "method": "integrated intensity ratio of optically thin v=0 lines, frequency corrected",
     "evidence": {
      "page": 15,
      "location": "Table 6",
      "quote": "| VX Sgr    | 29 Si/ 30 Si    | 4 ± 1       |"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 15,
    "location": "Sect. 3.5",
    "quote": "The high 29 Si/ 30 Si ratio of 4 ± 1 measured in VX Sgr is outside the range of almost all measured Si ratios in evolved stars and in the local galaxy in general."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 15
    },
    "values": [
     {
      "value": "4",
      "tokens": [
       "4"
      ],
      "quote": {
       "verdict": "exact",
       "page": 15
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#10",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "30SiS",
   "species_raw": "30SiS",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 15,
    "location": "Table 6",
    "quote": "| VX Sgr    | 29 Si/ 30 Si    | 4 ± 1       |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 15
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#11",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "CS",
   "species_raw": "CS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "CS is detected in one transition in 10/17 sources, of which five sources also show a 13 CS line: GY Aql, IRC+10011, IRC10529, VX Sgr, and W Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#12",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "13CS",
   "species_raw": "13CS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "CS is detected in one transition in 10/17 sources, of which five sources also show a 13 CS line: GY Aql, IRC+10011, IRC10529, VX Sgr, and W Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#13",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlF",
   "species_raw": "AlF",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "AlF is detected in 7/17 sources - GY Aql, IRC+10011, IRC-10529, U Her, W Aql, and the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#14",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H2S",
   "species_raw": "H2S",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "H2S has one detected transition, in 5/17 sources: AH Sco, GY Aql, IRC+10011, IRC-10529, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#15",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlOH",
   "species_raw": "AlOH",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 10,
    "location": "Sect. 3.3.2",
    "quote": "AlOH has two � = 0 transitions, and is detected in 5/17 sources: AH Sco, GY Aql, IRC+10011, U Her, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 10
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#16",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlO",
   "species_raw": "AlO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "AlO is detected in 9/17 sources of which four also show vibrationally excited transitions: R Aql, U Her, and the RSGs AH Sco and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#17",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO",
   "species_raw": "SO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 NJ = 55 - 44",
    "v=0 NJ = 65 - 54",
    "v=1 NJ = 67 - 56"
   ],
   "region": "shell-like distribution",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 15,
    "location": "Sect. 3.4.2",
    "quote": "The two red supergiants, VX Sgr and AH Sco, are detected in seven and six SO transitions, respectively, out of the seven total detected in ATOMIUM."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 15
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#18",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "34SO",
   "species_raw": "34SO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "Three of these sources - AH Sco, U Her, and VX Sgr - are seen in both SO isotopologues and its � = 1 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#19",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "33SO",
   "species_raw": "33SO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.5",
    "quote": "Three of these sources - AH Sco, U Her, and VX Sgr - are seen in both SO isotopologues and its � = 1 transition."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#20",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "SO2",
   "species_raw": "SO2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 JKa,Kc = 140,14 - 131,13",
    "v2=1",
    "v1=1 (tentative)"
   ],
   "region": "shell-like distribution",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "SO2 in the high-energy vibrationally excited �2 = 2 and �1 = 1 transitions, detected in the RSGs AH Sco and VX Sgr, respectively."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#21",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "34SO2",
   "species_raw": "34SO2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "Six of these sources have detections of both 34 SO2 and vibrationally excited SO2: AH Sco, R Aql, R Hya, RW Sco, U Her, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#22",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "H2O is detected in all the sources in our sample except the two S-type stars, in several high-lying rotational transitions with lower state energy levels above ∼3900 K, including high vibrational energy states."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#23",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "PO",
   "species_raw": "PO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Fig. 1",
    "quote": "| VX Sgr    | 6.0e-05 |    3 |     6 |     9 |    2 |     1 |     0 |      0 |     1 |      2 |     4 |   12 |    66 |     7 |    2 |     7 |    4 |    11 |"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#24",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "TiO",
   "species_raw": "TiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0",
    "v=1",
    "v=2"
   ],
   "region": "out to 65 R*",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "TiO is detected in 7/17 sources, with vibrationally excited transitions detected in three sources: R Hya, and the RSGs AH Sco and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#25",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "TiO2",
   "species_raw": "TiO2",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "inner wind, 14 R* extent",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 7,
    "location": "Sect. 3.2",
    "quote": "Another surprising observation is that TiO extends further out than TiO2 in the only star where TiO2 is detected: the RSG VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 7
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#26",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "OH",
   "species_raw": "OH",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v=0 doublets"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 11,
    "location": "Sect. 3.3.6",
    "quote": "OH is detected in 6/17 sources, of which five show both detected � = 0 doublets: R Aql, R Hya, S Pav, T Mic, and VX Sgr."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 11
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#27",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "NaCl",
   "species_raw": "NaCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "It is perhaps unexpected that the chlorides are missing in the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#28",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "KCl",
   "species_raw": "KCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "It is perhaps unexpected that the chlorides are missing in the RSGs AH Sco and VX Sgr"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#29",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "NS",
   "species_raw": "NS",
   "variant": "",
   "status": "tentative",
   "transitions": [
    "v=0 J = 11/2 - 9/2, Ω = 1/2, F = 13/2 - 11/2 f",
    "J = 11/2 - 9/2, Ω = 1/2, F = 11/2 - 9/2 f"
   ],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 16,
    "location": "Sect. 3.6",
    "quote": "U253.973, seen in AH Sco, IRC-10529, and VX Sgr, is possibly due to NS"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 16
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#30",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "C17O",
   "species_raw": "C17O",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 3.3.1",
    "quote": "C 17 O is only detected in two sources: IRC-10529 and W Aql."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...681A..50W#vx-sgr#31",
   "star": "vx-sgr",
   "bibcode": "2024A&A...681A..50W",
   "year": 2024,
   "species": "AlCl",
   "species_raw": "AlCl",
   "variant": "",
   "status": "not_detected",
   "transitions": [],
   "region": "",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3.1",
    "quote": "Furthermore, another chlorinebearing molecule, AlCl, is only found in the S-type star W Aql"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ah-sco#1",
   "star": "ah-sco",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "CO band heads λ > 2.3 µm",
    "M-band CO lines"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY, VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "The most important features that our model can reproduce in this wavelength range are the CO absorption lines at λ = 2.29 - 2.5µm as well as the water signatures at λ = 1.8 - 2.2 µm and towards the upper edge of the K band at λ > 2.35µm."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ah-sco#2",
   "star": "ah-sco",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "K-band water features"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "The most important features that our model can reproduce in this wavelength range are the CO absorption lines at λ = 2.29 - 2.5µm as well as the water signatures at λ = 1.8 - 2.2 µm and towards the upper edge of the K band at λ > 2.35µm."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ah-sco#3",
   "star": "ah-sco",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "4.0 µm band",
    "8.2 µm feature"
   ],
   "region": "extended atmospheric layers, between 2 and 3 stellar radii",
   "facility": "VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.2",
    "quote": "Our model matches better the spectra than MARCS at λ > 4.0µm, specifically for AH Sco (Fig. 3), where the SiO features appear in emission and MARCS does not reproduce."
   },
   "observations": [
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#kw-sgr#1",
   "star": "kw-sgr",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "CO band heads λ > 2.3 µm",
    "M-band CO lines"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/AMBER, VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.3",
    "quote": "In Fig. A.8, the depth of the CO bands (λ > 2.3µm) it is not matched by our model, while the same model fits better the MATISSE data (Fig. A.4)."
   },
   "observations": [
    0,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#kw-sgr#2",
   "star": "kw-sgr",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "K-band water features"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/AMBER",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.3",
    "quote": "a possible explanation for this mismatch could be that for increasing ˙M, the models still fail to reproduce the extension of the water or CO layers."
   },
   "observations": [
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#kw-sgr#3",
   "star": "kw-sgr",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "4.0 µm band",
    "8.2 µm feature"
   ],
   "region": "extended atmospheric layers, between 2 and 3 stellar radii",
   "facility": "VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.2",
    "quote": "The most important feature that our model can reproduce in the L band is the SiO absorption band at λ = 4.0µm."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v602-car#1",
   "star": "v602-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "CO band heads λ > 2.3 µm",
    "M-band CO lines"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY, VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2.3",
    "quote": "Most notably, θUD increases at the CO band heads at λ > 2.3 µm and at the SiO line at λ = 4.0 µm by about a factor of 2, and in the M band, dominated by CO lines, up to a factor of 3-5."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v602-car#2",
   "star": "v602-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "K-band water features"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "The most important features that our model can reproduce in this wavelength range are the CO absorption lines at λ = 2.29 - 2.5µm as well as the water signatures at λ = 1.8 - 2.2 µm and towards the upper edge of the K band at λ > 2.35µm."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v602-car#3",
   "star": "v602-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "4.0 µm band",
    "8.2 µm feature"
   ],
   "region": "extended atmospheric layers, between 2 and 3 stellar radii",
   "facility": "VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2.3",
    "quote": "Most notably, θUD increases at the CO band heads at λ > 2.3 µm and at the SiO line at λ = 4.0 µm by about a factor of 2, and in the M band, dominated by CO lines, up to a factor of 3-5."
   },
   "observations": [
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ck-car#1",
   "star": "ck-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "CO band heads λ > 2.3 µm",
    "M-band CO lines"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY, VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2.3",
    "quote": "Most notably, θUD increases at the CO band heads at λ > 2.3 µm and at the SiO line at λ = 4.0 µm by about a factor of 2, and in the M band, dominated by CO lines, up to a factor of 3-5."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ck-car#2",
   "star": "ck-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "K-band water features"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "The most important features that our model can reproduce in this wavelength range are the CO absorption lines at λ = 2.29 - 2.5µm as well as the water signatures at λ = 1.8 - 2.2 µm and towards the upper edge of the K band at λ > 2.35µm."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#ck-car#3",
   "star": "ck-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "4.0 µm band",
    "8.2 µm feature"
   ],
   "region": "extended atmospheric layers, between 2 and 3 stellar radii",
   "facility": "VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2.3",
    "quote": "Most notably, θUD increases at the CO band heads at λ > 2.3 µm and at the SiO line at λ = 4.0 µm by about a factor of 2, and in the M band, dominated by CO lines, up to a factor of 3-5."
   },
   "observations": [
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v460-car#1",
   "star": "v460-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "CO band heads λ > 2.3 µm",
    "M-band CO lines"
   ],
   "region": "extended atmospheric layers; less extended than in the other targets",
   "facility": "VLTI/GRAVITY, VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2.3",
    "quote": "V460 Car shows clearly less extended layers compared to the other targets, which could be caused by a lower luminosity and lower mass-loss rate."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v460-car#2",
   "star": "v460-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "K-band water features"
   ],
   "region": "extended atmospheric layers (MOLsphere)",
   "facility": "VLTI/GRAVITY",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "The most important features that our model can reproduce in this wavelength range are the CO absorption lines at λ = 2.29 - 2.5µm as well as the water signatures at λ = 1.8 - 2.2 µm and towards the upper edge of the K band at λ > 2.35µm."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024A&A...683A..19G#v460-car#3",
   "star": "v460-car",
   "bibcode": "2024A&A...683A..19G",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "4.0 µm band",
    "8.2 µm feature"
   ],
   "region": "extended atmospheric layers",
   "facility": "VLTI/MATISSE",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.2",
    "quote": "The most important feature that our model can reproduce in the L band is the SiO absorption band at λ = 4.0µm."
   },
   "observations": [
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024AJ....167...94H#vy-cma#1",
   "star": "vy-cma",
   "bibcode": "2024AJ....167...94H",
   "year": 2024,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J=2-1"
   ],
   "region": "inner ejecta and ALMA clumps A–D (including a C–D arc-like outflow and new outflow B′), plus an older opaque outer ejecta shell at r ~ 3000–8000 AU",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 2",
    "quote": "Figure 2 shows the 12CO emission at the clumps in two representative channels."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024AJ....167...94H#vy-cma#2",
   "star": "vy-cma",
   "bibcode": "2024AJ....167...94H",
   "year": 2024,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J=2-1"
   ],
   "region": "ALMA clumps A–D",
   "facility": "ALMA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 3",
    "quote": "In Table 3 we summarize the range of Doppler velocities measured toward each clump in the 12CO and 13CO image cubes."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#1",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "PO",
   "species_raw": "PO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5.5 → 4.5 e",
    "J = 5.5 → 4.5 f"
   ],
   "region": "spherical, star-centred region with radius ~60 R* (0.5\"); absent from the SW Fan and the cloudlets",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [
    {
     "kind": "abundance",
     "value": "1.4e-7",
     "error": "0.5e-7",
     "limit": "none",
     "unit": "relative to H2",
     "method": "ESCAPADE non-LTE radiative transfer (escape probability)",
     "evidence": {
      "page": 3,
      "location": "Sect. 4.1",
      "quote": "The fractional abundances of PO and PN in the spherical source in the envelope of VY CMa are f = 1.4 (0.5) × 10 -7 and 4.4 (1.5) × 10 -8 , respectively, relative to H2."
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "the emission of PO is confined to within 0.5″ of the star, or 60 R*, in a roughly circular shape"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": [
     {
      "value": "1.4e-7",
      "tokens": [
       "1.4"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#2",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "PN",
   "species_raw": "PN",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5 → 4"
   ],
   "region": "spherical, star-centred region (~60 R*)",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [
    {
     "kind": "abundance",
     "value": "4.4e-8",
     "error": "1.5e-8",
     "limit": "none",
     "unit": "relative to H2",
     "method": "ESCAPADE non-LTE radiative transfer (escape probability)",
     "evidence": {
      "page": 3,
      "location": "Sect. 4.1",
      "quote": "The fractional abundances of PO and PN in the spherical source in the envelope of VY CMa are f = 1.4 (0.5) × 10 -7 and 4.4 (1.5) × 10 -8 , respectively, relative to H2."
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "PN emission has almost an identical distribution with a similar elongation."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": [
     {
      "value": "4.4e-8",
      "tokens": [
       "4.4"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#3",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "PN",
   "species_raw": "PN",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5 → 4"
   ],
   "region": "extended shocked material: SW Fan (~1.5–2\" southwest) and Cloudlets I–IV (1.25–2\" to the north, east and west)",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [
    {
     "kind": "abundance",
     "value": "0.2e-8 - 2.6e-8",
     "error": "",
     "limit": "range",
     "unit": "relative to H2",
     "method": "ESCAPADE non-LTE, asymmetric wind (cone) approximation for the SW Fan",
     "components": "SW Fan and Cloudlets I–IV, Table 2",
     "evidence": {
      "page": 5,
      "location": "Table 2",
      "quote": "| ...        | Cloudlet II  | ∼0.2 ×10 -8         |"
     },
     "evidence_max": {
      "page": 5,
      "location": "Table 2",
      "quote": "| ...        | SW Fan       | (2.6 ± 0.9) × 10 -8 |"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "However, PN also has weaker emission reaching 1 5 to the southwest, present in an outflow resembling a \"fan\" structure about 2″ across."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": [
     {
      "value": "0.2e-8 - 2.6e-8",
      "tokens": [
       "0.2",
       "2.6"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true,
      "quote_max": {
       "verdict": "exact",
       "page": 5
      }
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#4",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "NS",
   "species_raw": "NS",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5.5 → 4.5 e"
   ],
   "region": "SW Fan and Cloudlets I–IV",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "NS (dipole moment: 1.81D) is very prominent in the SW Fan and the four cloudlets and shows a remarkable similarity to PN."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#5",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5 → 4 (v = 0)"
   ],
   "region": "SW Fan and other structures; not present in the cloudlets",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "SiO emission is clearly present in the SW Fan but not in the cloudlets, although it traces other structures."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...971L..43R#vy-cma#6",
   "star": "vy-cma",
   "bibcode": "2024ApJ...971L..43R",
   "year": 2024,
   "species": "Na37Cl",
   "species_raw": "Na37Cl",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 19 → 18, v = 1"
   ],
   "region": "",
   "facility": "ALMA Band 6 + ARO SMT",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3",
    "quote": "Note that the f line has a weak, blue-shifted \"shoulder\" arising from the J = 19 → 18 transition of Na 37 Cl, v = 1."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024ApJ...974..113A#rho-cas#1",
   "star": "rho-cas",
   "bibcode": "2024ApJ...974..113A",
   "year": 2024,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first-overtone bandhead emission (λ = 2.3 - 2.38 µm)"
   ],
   "region": "extended circumstellar envelope/CO shell around the photosphere, asymmetric, radius 1.45 mas",
   "facility": "CHARA MYSTIC K-band",
   "quantities": [
    {
     "kind": "other",
     "value": "2.91",
     "error": "±0.19",
     "limit": "none",
     "unit": "mas (angular diameter of the CO-emitting circumstellar envelope)",
     "method": "OITOOLS image reconstruction / model fit of the CO-band visibilities",
     "evidence": {
      "page": 13,
      "location": "Sect. 5",
      "quote": "The OITOOLS and SURFING software measure the outer diameter of the circumstellar envelope as 2.91± 0.19 mas and 2.96 mas, respectively."
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 16,
    "location": "Sect. 7",
    "quote": "Our analysis also shows that the V 2 and ϕ data appear different in the CO bandhead emission lines (λ = 2.31 - 2.38 µm), leading to the detection of an extended circumstellar envelope of size with a diameter of 2.91 ± 0.19 mas."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 16
    },
    "values": [
     {
      "value": "2.91",
      "tokens": [
       "2.91"
      ],
      "quote": {
       "verdict": "exact",
       "page": 13
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2024MNRAS.527L..88D#alf-ori#1",
   "star": "alf-ori",
   "bibcode": "2024MNRAS.527L..88D",
   "year": 2024,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "2-0",
    "3-1",
    "4-2",
    "5-3"
   ],
   "region": "SiO layer in the extended atmosphere, about 2 mas above the stellar photosphere; inhomogeneous distribution across the stellar disk at three epochs (Dec. 2018, Feb. 2020, Dec. 2020)",
   "facility": "VLTI/MATISSE L-band",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3",
    "quote": "The SiO lines are weak, ≈ 20% of the pseudocontinuum , and are in absorption."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#1",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 2 - 1"
   ],
   "region": "extended asymmetric CSE out to 11.4\" (SE); arcs/shells, SW blob, bridge between continuum components A and B",
   "facility": "NOEMA + IRAM 30m",
   "quantities": [
    {
     "kind": "abundance",
     "value": "2e-4",
     "error": "",
     "limit": "none",
     "unit": "relative to H2",
     "method": "assumed (typical M-type AGB value)",
     "evidence": {
      "page": 6,
      "location": "Sect. 4.1",
      "quote": "Assuming the CO abundance typically assumed for an M-type AGB star (CO/H2 = 2 × 10 -4 )"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 5,
    "location": "Sect. 4.1",
    "quote": "We detect emission from 12 CO and 13 CO and for the first time also from C 18 O towards NML Cyg."
   },
   "observations": [
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": [
     {
      "value": "2e-4",
      "tokens": [
       "2"
      ],
      "quote": {
       "verdict": "exact",
       "page": 6
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#2",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 2 - 1"
   ],
   "region": "extended CSE, SW blob, bridge between components A and B",
   "facility": "NOEMA + IRAM 30m",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 5,
    "location": "Sect. 4.1",
    "quote": "We detect emission from 12 CO and 13 CO and for the first time also from C 18 O towards NML Cyg."
   },
   "observations": [
    0,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#3",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "C18O",
   "species_raw": "C18O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 2 - 1"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": true,
   "evidence": {
    "page": 5,
    "location": "Sect. 4.1",
    "quote": "We detect emission from 12 CO and 13 CO and for the first time also from C 18 O towards NML Cyg."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#4",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0, J = 5 - 4",
    "v = 1, J = 5 - 4"
   ],
   "region": "out to 2.8\"–4.5\" (v=0); v=1 compact near star; high-velocity inner component",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 4.3",
    "quote": "The SiO v = 0, J = 5 - 4 emission is seen across the range [-62; 55] kms -1 , whereas the SiO v = 1, J = 5 - 4 emission is limited to the range [-37; 46] kms -1 ."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#5",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "29SiO",
   "species_raw": "29SiO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "compact, centred on star",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3.1.1",
    "quote": "This matches the emission peaks of a selection of high-S/N and rather compact molecular emission lines from SiO, 29 SiO, SiS, 29 SiS, and H2O well within the synthesised beam size"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#6",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "SiS",
   "species_raw": "SiS",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0, J = 12 - 11",
    "v = 1, J = 12 - 11",
    "v = 2"
   ],
   "region": "compact, centred on star",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 4.3",
    "quote": "We find SiS v = 0, J = 12 - 11 emission across [-53, 46] kms -1 and SiS v = 1, J = 12 - 11 emission across [-32, 26] kms -1 ."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#7",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "29SiS",
   "species_raw": "29SiS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "compact, centred on star",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3.1.1",
    "quote": "This matches the emission peaks of a selection of high-S/N and rather compact molecular emission lines from SiO, 29 SiO, SiS, 29 SiS, and H2O well within the synthesised beam size"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#8",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "Si33S",
   "species_raw": "Si33S",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0",
    "v = 2"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "Si33S,v = 2\nNaCl\n34SO2\nSi33S"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#9",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "SO",
   "species_raw": "SO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 56 - 45"
   ],
   "region": "shell-like, extends to ~3\" with SE extension; absorption towards component A",
   "facility": "NOEMA + IRAM 30m",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3.1.2",
    "quote": "Pencil-beam spectra of selected transitions of SO2, SO, H2S, and PN, extracted towards the peak of component A reveal strong emission lines with a lowered emission and even absorption at blue-shifted velocities"
   },
   "observations": [
    0,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#10",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "34SO",
   "species_raw": "34SO",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "KCl\n34SO\nSiO,v = 1"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#11",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "SO2",
   "species_raw": "SO2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "JKa,Kc = 111,11 - 100,10",
    "v2 = 1"
   ],
   "region": "out to ~3\" with SE-NW substructure, ring-like structure; absorption towards component A in some lines",
   "facility": "NOEMA + IRAM 30m",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.2.1",
    "quote": "We observe that the detected SO2 emission shows a diverse range of behaviour: some transitions show the absorption feature towards the peak of component A mentioned above, whereas others show distinct emission in this same line of sight and velocity range (Fig. 2)."
   },
   "observations": [
    0,
    1,
    2
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#12",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "34SO2",
   "species_raw": "34SO2",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "Na37Cl,v = 1 SO\n34SO2\n34SO2"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#13",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "SO17O",
   "species_raw": "SO17O",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "KCl,v = 1\nSO17O\nSO2 U"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#14",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "H2S",
   "species_raw": "H2S",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 22,0 - 11,1"
   ],
   "region": "correlated with dust continuum components A and B and the bridge, out to ~1.4\"",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1",
    "quote": "We find that the H2S emitting region is strongly correlated with the continuum emission presented in Sect. 3 and only extends somewhat beyond that, out to a distance of ≈ 1 ′′ .4 from the star"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#15",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "H233S",
   "species_raw": "H233S",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "components A, bridge and B",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3.1.3",
    "quote": "The morphology of the emission from H2S and H 33 2 S traces the location of component A, the 'bridge' fromA to B, and, finally, the location of component B"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#16",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "PN",
   "species_raw": "PN",
   "variant": "",
   "status": "detected",
   "transitions": [
    "5 - 4"
   ],
   "region": "towards star and components A and B",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3.1.2",
    "quote": "Pencil-beam spectra of selected transitions of SO2, SO, H2S, and PN, extracted towards the peak of component A reveal strong emission lines"
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#17",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "KCl",
   "species_raw": "KCl",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0",
    "v = 1",
    "v = 2",
    "v = 3",
    "v = 4"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": true,
   "evidence": {
    "page": 5,
    "location": "Sect. 4",
    "quote": "Here, KCl and its isotopologue K 37 Cl are have been identified for the first time around an M-type (carbon-poor) supergiant."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#18",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "K37Cl",
   "species_raw": "K37Cl",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0",
    "v = 1",
    "v = 2"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": true,
   "evidence": {
    "page": 5,
    "location": "Sect. 4",
    "quote": "Here, KCl and its isotopologue K 37 Cl are have been identified for the first time around an M-type (carbon-poor) supergiant."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#19",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "NaCl",
   "species_raw": "NaCl",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0",
    "v = 1",
    "v = 2",
    "v = 3",
    "v = 4"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "NaCl,v = 4 Na37Cl,v = 1 SO"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#20",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "Na37Cl",
   "species_raw": "Na37Cl",
   "variant": "",
   "status": "detected",
   "transitions": [
    "v = 0",
    "v = 1"
   ],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "SiS,v = 2\nNa37Cl\nNaCl,v = 3"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#21",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "TiO2",
   "species_raw": "TiO2",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "NaCl,v = 2\nTiO2\nKCl,v = 1"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#22",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "OCS",
   "species_raw": "OCS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "KCl,v = 3\nOCS\nNaCl,v = 1"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#23",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "AlOH",
   "species_raw": "AlOH",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "SO2 SO2, 2 = 1\nAlOH\nK37Cl,v = 2"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#24",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "13CS",
   "species_raw": "13CS",
   "variant": "",
   "status": "detected",
   "transitions": [],
   "region": "",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 14,
    "location": "Fig. A.1, line labels",
    "quote": "OCS\n13CS\nNaCl,v = 1 o-H2O, 2 = 1"
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 14
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...698A.179D#nml-cyg#25",
   "star": "nml-cyg",
   "bibcode": "2025A&A...698A.179D",
   "year": 2025,
   "species": "H2O",
   "species_raw": "H2O",
   "variant": "",
   "status": "detected",
   "transitions": [
    "o-H2O v2 = 1",
    "J = 22,0 − 11,1"
   ],
   "region": "compact, centred on star",
   "facility": "NOEMA",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 9,
    "location": "Sect. 5.1",
    "quote": "coincide with the northern portion of component A and the region where we detect thermal H2O and SiO emission"
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 9
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...700L..11S#stephenson-2-dfk-52#1",
   "star": "stephenson-2-dfk-52",
   "bibcode": "2025A&A...700L..11S",
   "year": 2025,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 2 - 1"
   ],
   "region": "extended asymmetric outflow up to ~45,000 au: arcs, loops, a bar-like detached equatorial component and a compact central component",
   "facility": "ALMA Band 6 (12m + ACA)",
   "quantities": [
    {
     "kind": "abundance",
     "value": "2e-4",
     "error": "",
     "limit": "none",
     "unit": "relative to H2",
     "method": "adopted in LIME RT model",
     "evidence": {
      "page": 5,
      "location": "Table B.1",
      "quote": "| 12 CO abundance w.r.t. H2 | 2 × 10 -4          |"
     }
    },
    {
     "kind": "isotopic_ratio",
     "value": "5",
     "error": "",
     "limit": "none",
     "unit": "12CO/13CO",
     "method": "comparison of ISM-free channels (≈)",
     "evidence": {
      "page": 4,
      "location": "Sect. 4",
      "quote": "leads to 12 CO/ 13 CO≈ 5 (Fig. 2b)"
     }
    },
    {
     "kind": "mass",
     "value": "0.05",
     "error": "",
     "limit": "none",
     "unit": "M_sun (equatorial component)",
     "method": "LIME two-component RT model",
     "evidence": {
      "page": 1,
      "location": "Abstract",
      "quote": "a fast (27 kms -1 ) detached equatorial component with M∼0.05M⊙"
     }
    },
    {
     "kind": "other",
     "value": "3e-6",
     "error": "",
     "limit": "none",
     "unit": "mass-loss rate, M_sun yr-1 (slow spherical component)",
     "method": "LIME two-component RT model",
     "evidence": {
      "page": 1,
      "location": "Abstract",
      "quote": "a slow (10kms -1 ) spherical envelope with ˙M ∼ 3 × 10 -6 M⊙ yr -1"
     }
    },
    {
     "kind": "kinetic_temperature",
     "value": "15",
     "error": "",
     "limit": "lower",
     "unit": "K",
     "method": "minimum Tkin floor adopted in the LIME RT model (power-law profile with log-slope alpha = 1 from the stellar temperature and radius)",
     "evidence": {
      "page": 5,
      "location": "Appendix B",
      "quote": "A minimum kinetic temperature, Tmin = 15K, is also needed because this power law reaches unphysically low values at large radii where the torus is found."
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3.2",
    "quote": "With a maximum radius of ∼7.5 ′′ , the integrated 12 CO emission is significantly more extended than SiO."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": [
     {
      "value": "2e-4",
      "tokens": [
       "2"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     },
     {
      "value": "5",
      "tokens": [
       "5"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "0.05",
      "tokens": [
       "0.05"
      ],
      "quote": {
       "verdict": "exact",
       "page": 1
      },
      "in_quote": true
     },
     {
      "value": "3e-6",
      "tokens": [
       "3"
      ],
      "quote": {
       "verdict": "exact",
       "page": 1
      },
      "in_quote": true
     },
     {
      "value": "15",
      "tokens": [
       "15"
      ],
      "quote": {
       "verdict": "exact",
       "page": 5
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...700L..11S#stephenson-2-dfk-52#2",
   "star": "stephenson-2-dfk-52",
   "bibcode": "2025A&A...700L..11S",
   "year": 2025,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 2 - 1"
   ],
   "region": "extended envelope",
   "facility": "ALMA ACA Band 6",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 4",
    "quote": "However, comparison of the 13 CO and 12 CO emission across the high signal-to-noise ratio channels free of ISM contamination leads to 12 CO/ 13 CO≈ 5 (Fig. 2b)."
   },
   "observations": [
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025A&A...700L..11S#stephenson-2-dfk-52#3",
   "star": "stephenson-2-dfk-52",
   "bibcode": "2025A&A...700L..11S",
   "year": 2025,
   "species": "SiO",
   "species_raw": "SiO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "J = 5 - 4"
   ],
   "region": "spatially unresolved, at the stellar position",
   "facility": "ALMA Band 6 (12m + ACA)",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 2,
    "location": "Sect. 3.2",
    "quote": "SiO J = 5 - 4 is spatially unresolved, and parabolic in line shape."
   },
   "observations": [
    0,
    1
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 2
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.540L..28K#hd-144812#1",
   "star": "hd-144812",
   "bibcode": "2025MNRAS.540L..28K",
   "year": 2025,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first-overtone band heads (Δv=2)"
   ],
   "region": "rotating circumstellar/circumbinary disk or ring of ejected gas",
   "facility": "Gemini South IGRINS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "3500",
     "error": "± 200",
     "limit": "none",
     "unit": "K",
     "method": "LTE disk/ring model (Kraus et al. 2000)",
     "evidence": {
      "page": 3,
      "location": "Table 1",
      "quote": "| 𝑇CO 𝑁CO 12 C/ 13 C | 3500 ± 200 K 8 ± 2 × 10 20 cm -2 2.5 ± 0.5 |"
     }
    },
    {
     "kind": "column_density",
     "value": "8e20",
     "error": "± 2e20",
     "limit": "none",
     "unit": "cm-2",
     "method": "LTE disk/ring model (Kraus et al. 2000)",
     "evidence": {
      "page": 3,
      "location": "Table 1",
      "quote": "| 𝑇CO 𝑁CO 12 C/ 13 C | 3500 ± 200 K 8 ± 2 × 10 20 cm -2 2.5 ± 0.5 |"
     }
    },
    {
     "kind": "isotopic_ratio",
     "value": "2.5",
     "error": "±0.5",
     "limit": "none",
     "unit": "12C/13C",
     "method": "LTE disk/ring model",
     "evidence": {
      "page": 3,
      "location": "Sect. 3.3",
      "quote": "12 C/ 13 C = 2.5±0.5"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3.3",
    "quote": "The most pronounced feature in the 𝐾-band spectrum of HD 144812 is the emission from the first-overtone bands of the CO molecule, with four band heads of the 12 CO isotope and three of 13 CO (Fig. 1)."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "3500",
      "tokens": [
       "3500"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     },
     {
      "value": "8e20",
      "tokens": [
       "8"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     },
     {
      "value": "2.5",
      "tokens": [
       "2.5"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.540L..28K#hd-144812#2",
   "star": "hd-144812",
   "bibcode": "2025MNRAS.540L..28K",
   "year": 2025,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first-overtone band heads (Δv=2)"
   ],
   "region": "rotating circumstellar/circumbinary disk or ring of ejected gas",
   "facility": "Gemini South IGRINS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "3500",
     "error": "± 200",
     "limit": "none",
     "unit": "K",
     "method": "LTE disk/ring model (Kraus et al. 2000), shared with 12CO",
     "evidence": {
      "page": 3,
      "location": "Table 1",
      "quote": "| 𝑇CO 𝑁CO 12 C/ 13 C | 3500 ± 200 K 8 ± 2 × 10 20 cm -2 2.5 ± 0.5 |"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3.3",
    "quote": "Highlighted is the enrichment of the ejected gas in 13 CO, as this is inferred from the low carbon isotope ratio 12 C/ 13 C = 2.5±0.5."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "3500",
      "tokens": [
       "3500"
      ],
      "quote": {
       "verdict": "exact",
       "page": 3
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#ba-1-558#1",
   "star": "ba-1-558",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "rotating circumstellar ring/disk",
   "facility": "Gemini North GNIRS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "2200",
     "error": "100",
     "limit": "none",
     "unit": "K",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004320.97+414039.6 | 2200±100  | (3±1) × 10 21  | 3±1"
     }
    },
    {
     "kind": "column_density",
     "value": "3e21",
     "error": "1e21",
     "limit": "none",
     "unit": "cm-2",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004320.97+414039.6 | 2200±100  | (3±1) × 10 21  | 3±1"
     }
    },
    {
     "kind": "isotopic_ratio",
     "value": "3",
     "error": "1",
     "limit": "none",
     "unit": "12CO/13CO",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004320.97+414039.6 | 2200±100  | (3±1) × 10 21  | 3±1"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3",
    "quote": "We detect CO band emission from J004320.97+414039.6 and J004621.08+421308.2"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "2200",
      "tokens": [
       "2200"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "3e21",
      "tokens": [
       "3"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "3",
      "tokens": [
       "3"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#ba-1-558#2",
   "star": "ba-1-558",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "rotating circumstellar ring/disk",
   "facility": "Gemini North GNIRS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "2200",
     "error": "100",
     "limit": "none",
     "unit": "K",
     "method": "LTE Keplerian disk CO band model (shared with 12CO)",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004320.97+414039.6 | 2200±100  | (3±1) × 10 21  | 3±1"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Nevertheless, the high enrichment in 13 CO in the spectrum of this object appears to be real"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "2200",
      "tokens": [
       "2200"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#wb92a-895#1",
   "star": "wb92a-895",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "CO",
   "species_raw": "12CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "rotating circumstellar ring/disk",
   "facility": "Gemini North GNIRS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "1500",
     "error": "100",
     "limit": "none",
     "unit": "K",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004621.08+421308.2 | 1500±100  | (5±1) × 10 22  | 50±10"
     }
    },
    {
     "kind": "column_density",
     "value": "5e22",
     "error": "1e22",
     "limit": "none",
     "unit": "cm-2",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004621.08+421308.2 | 1500±100  | (5±1) × 10 22  | 50±10"
     }
    },
    {
     "kind": "isotopic_ratio",
     "value": "50",
     "error": "10",
     "limit": "none",
     "unit": "12CO/13CO",
     "method": "LTE Keplerian disk CO band model",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004621.08+421308.2 | 1500±100  | (5±1) × 10 22  | 50±10"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 3,
    "location": "Sect. 3",
    "quote": "We detect CO band emission from J004320.97+414039.6 and J004621.08+421308.2"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 3
    },
    "values": [
     {
      "value": "1500",
      "tokens": [
       "1500"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "5e22",
      "tokens": [
       "5"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     },
     {
      "value": "50",
      "tokens": [
       "50"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#wb92a-895#2",
   "star": "wb92a-895",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "13CO",
   "species_raw": "13CO",
   "variant": "",
   "status": "detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "rotating circumstellar ring/disk",
   "facility": "Gemini North GNIRS",
   "quantities": [
    {
     "kind": "excitation_temperature",
     "value": "1500",
     "error": "100",
     "limit": "none",
     "unit": "K",
     "method": "LTE Keplerian disk CO band model (shared with 12CO)",
     "evidence": {
      "page": 4,
      "location": "Table 2",
      "quote": "| J004621.08+421308.2 | 1500±100  | (5±1) × 10 22  | 50±10"
     }
    }
   ],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3",
    "quote": "Therefore, the 13 CO band heads become prominent in the observed spectrum despite the 50 times lower column density of the 13 CO gas."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": [
     {
      "value": "1500",
      "tokens": [
       "1500"
      ],
      "quote": {
       "verdict": "exact",
       "page": 4
      },
      "in_quote": true
     }
    ]
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#lggs-j004229-87+410551-8#1",
   "star": "lggs-j004229-87+410551-8",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "",
   "facility": "Gemini North GNIRS",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 5,
    "location": "Sect. 4.1.1",
    "quote": "The absence of both Pfund line and CO band emission suggests that neither the wind nor the equatorial environment of the star are dense enough to create detectable emission."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.541.4049K#ba-1-621#1",
   "star": "ba-1-621",
   "bibcode": "2025MNRAS.541.4049K",
   "year": 2025,
   "species": "CO",
   "species_raw": "CO",
   "variant": "",
   "status": "not_detected",
   "transitions": [
    "first overtone band heads"
   ],
   "region": "",
   "facility": "Gemini North GNIRS",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 6,
    "location": "Sect. 4.1.2",
    "quote": "Our 𝐾-band spectrum of J004415.00+420156.2 displays only emission from the Pfund series."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 6
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.543.3214A#wray-16-232#1",
   "star": "wray-16-232",
   "bibcode": "2025MNRAS.543.3214A",
   "year": 2025,
   "species": "C60",
   "species_raw": "C60",
   "variant": "",
   "status": "detected",
   "transitions": [
    "17.4 𝜇m",
    "18.9 𝜇m"
   ],
   "region": "northern and southern envelope pointings of the circumstellar shell; not seen toward the central source",
   "facility": "Spitzer IRS",
   "quantities": [],
   "first_detection_claim": true,
   "evidence": {
    "page": 5,
    "location": "Sect. 3.2 (v)",
    "quote": "the envelope spectra of WRAY 16-232 reveal distinct C60 features at 17.4 𝜇m and 18.9 𝜇m, whereas we did not notice these lines in the central source."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.543.3214A#wray-16-232#2",
   "star": "wray-16-232",
   "bibcode": "2025MNRAS.543.3214A",
   "year": 2025,
   "species": "H2",
   "species_raw": "H2",
   "variant": "",
   "status": "detected",
   "transitions": [
    "S(0)",
    "S(1)",
    "S(2)",
    "S(3)"
   ],
   "region": "S(0) and S(3) in both envelope pointings; S(2) toward the central object",
   "facility": "Spitzer IRS",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 4,
    "location": "Sect. 3.2 (iv)",
    "quote": "Both envelope pointings exhibit H2 rotational lines, including S(0) at 28.22 𝜇m and S(3) at 9.66 𝜇m. Additionally, the S(2) line at 12.28 𝜇m is detected in the spectrum of the central object."
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 4
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  },
  {
   "id": "2025MNRAS.543.3214A#wray-16-232#3",
   "star": "wray-16-232",
   "bibcode": "2025MNRAS.543.3214A",
   "year": 2025,
   "species": "PAH",
   "species_raw": "PAH",
   "variant": "",
   "status": "detected",
   "transitions": [
    "8.6 𝜇m",
    "11.2 𝜇m",
    "12.7 𝜇m",
    "16.4 𝜇m"
   ],
   "region": "northern and southern envelope; absent toward the central star",
   "facility": "Spitzer IRS",
   "quantities": [],
   "first_detection_claim": false,
   "evidence": {
    "page": 5,
    "location": "Sect. 3.2 (iv)",
    "quote": "Alongside the H2 lines, we also report the detection of prominent PAH bands at 8.6, 11.2, 12.7, and possibly 16.4 𝜇m, consistent with previous detections in other LBVs and cLBVs"
   },
   "observations": [
    0
   ],
   "audit": {
    "quote": {
     "verdict": "exact",
     "page": 5
    },
    "values": []
   },
   "model": "claude-opus-5-5",
   "extractor": "2.1.286 (Claude Code) print mode, no tools, effort default"
  }
 ]
};
