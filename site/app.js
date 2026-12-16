/* Atlas of Circumstellar Molecules around Evolved Massive Stars — static single-page front end.
 * Data comes from window.ATLAS (data/atlas.js, built by pipeline/build_site.py).
 * All model-extracted text is escaped before rendering. */
(() => {
  "use strict";

  const A = window.ATLAS;
  const chemistry = window.AtlasChemistry;
  const app = document.getElementById("app");
  const tooltip = document.getElementById("tooltip");

  // ---------- helpers ----------
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const byId = Object.fromEntries(A.stars.map((s) => [s.id, s]));
  const paperOf = Object.fromEntries(A.papers.map((p) => [p.bibcode, p]));
  // appended families keep the colours of the earlier ones (famVar is by position)
  const FAMILIES = ["C-bearing", "N-bearing", "Si-bearing", "S-bearing", "O/H-bearing", "P-bearing", "Metal-bearing", "Large carbonaceous molecules"];
  const famVar = (f) => `var(--fam-${FAMILIES.indexOf(f) + 1})`;
  const STATUS = { detected: "Detected", tentative: "Tentative", not_detected: "Upper limit / not detected" };
  const STATUS_SHORT = { detected: "Detected", tentative: "Tentative", not_detected: "Not detected" };
  const RANK = { detected: 0, tentative: 1, not_detected: 2 };
  // records made before protocol v5 carry no `emission`: masers were out of scope, so their lines are thermal
  // a scanned paper's text layer is OCR, so its audit matched quotes against OCR text, not the print
  const SCAN = {
    scan_ocr: { label: "Scan · OCR text", tip: "A scanned paper: its text layer was made by OCR. Quotes were matched against that text, not against the printed page; check them on the page." },
    scan_no_text: { label: "Scan · no text", tip: "A scanned paper without a text layer: nothing could be read for extraction." },
    scan_ocr_local: { label: "Scan · OCR by the atlas", tip: "A scanned paper without a text layer, OCR'd by the atlas (Tesseract). Quotes were matched against that OCR text, not against the printed page; subscripts, superscripts and Greek letters are often misread, so check species, names and values on the page." },
  };
  const verified = (p) => p?.text_source === "scan_ocr" || p?.text_source === "scan_ocr_local"
    ? `<span class="badge ok" title="${esc(SCAN[p.text_source].tip)}">${ICON.ok}${p.text_source === "scan_ocr" ? "Verified in OCR text" : "Found in atlas OCR text"}</span>`
    : `<span class="badge ok">${ICON.ok}Verified</span>`;
  // papers neither query of the literature search returned (protocol, "Other sources"): in the atlas, but outside the review
  const OUTSIDE_TIP = "Not returned by the literature search (queries Q1 and Q2). The paper was added by hand, then screened, checked and extracted like any other. Counts of the published review leave it out.";
  const outsideTag = (p) => p?.outside_search ? `<span class="badge neutral" title="${esc(OUTSIDE_TIP)}">Added outside the search</span>` : "";
  const scanTag = (p) => SCAN[p?.text_source] ? `<span class="badge neutral" title="${esc(SCAN[p.text_source].tip)}">${SCAN[p.text_source].label}</span>` : "";
  const EMISSION = { thermal: "Thermal lines", maser: "Maser lines only", thermal_and_maser: "Thermal and maser lines" };
  const emissionOf = (r) => r.emission || "thermal";
  // The papers that claim the first detection of a species in a star (the paper's claim, not checked against earlier records).
  const firstClaimHTML = (recs) => {
    const by = [...new Set(recs.filter((r) => r.first_detection_claim).map((r) => paperOf[r.bibcode]?.label || r.bibcode))];
    return by.length ? `<span class="mol-first small">First detection claimed by ${by.map(esc).join(", ")}</span>` : "";
  };
  const maserTag = (r) => emissionOf(r) === "thermal" ? "" : ` <span class="pill pill-sm" title="${EMISSION[emissionOf(r)]}">${emissionOf(r) === "maser" ? "maser" : "+ maser"}</span>`;
  const KIND = {
    column_density: "N", abundance: "X", excitation_temperature: "T<sub>ex</sub>", rotational_temperature: "T<sub>rot</sub>",
    kinetic_temperature: "T<sub>kin</sub>", mass: "M", isotopic_ratio: "ratio", abundance_ratio: "ratio",
    integrated_intensity: "∫T dv", line_width: "Δv", velocity: "v", other: "",
  };
  const sp = (key) => A.species[key] || { key, html: esc(key), name: "", family: "O/H-bearing" };
  const plural = (n, w) => `${n} ${w}${n === 1 || w.endsWith("species") ? "" : "s"}`;  // "species" is its own plural
  const glyph = (st) => `<span class="glyph ${esc(st)}" aria-hidden="true"></span>`;

  function sci(s) {
    return esc(s)
      .replace(/(\d+(?:\.\d+)?)\s*[eE]\s*([+-]?\d+)/g, (_, m, e) => (m === "1" || m === "1.0" ? "" : `${m} × `) + `10<sup>${e.replace("-", "−").replace("+", "")}</sup>`)
      .replace(/(\d)\s*-\s*(\d)/g, "$1–$2")
      .replace(/(<\/sup>)\s*-\s*(\d)/g, "$1 – $2");
  }
  function unit(u) {
    // exponents only: 'cm-2', 'km s-1', 'cm^3'; never counts inside formulas such as 'SO2'
    return esc(u).replace(/([A-Za-z☉])(?:\^(-?\d+)|(-\d+))(?![\d.])/g, (_, a, e1, e2) => `${a}<sup>${(e1 ?? e2).replace("-", "−")}</sup>`);
  }
  const errHTML = (e) => sci(String(e).replace(/^\s*±\s*/, ""));  // some papers' errors already carry the ±
  function qtyHTML(q) {
    const lim = { upper: "&lt; ", lower: "&gt; " }[q.limit] || "";
    const err = q.error ? ` ± ${errHTML(q.error)}` : "";
    return `<span class="qty"><span class="k">${KIND[q.kind] ?? esc(q.kind)}</span>${lim}${sci(q.value)}${err} ${unit(q.unit)}</span>`;
  }

  // "cell": a value quoted as a single table cell, found as a whole cell in a row naming the star or species (verify.py)
  const quoteOk = (q) => q && (q.verdict === "exact" || q.verdict === "exact_moved" || q.verdict === "cell");
  // a range across components has a second quote for its maximum; the value is only as good as the worse of the two
  const worstQuote = (v) => (v.quote_max && !quoteOk(v.quote_max) ? v.quote_max : v.quote);
  const valueOk = (v) => v.in_quote && (!v.quote || quoteOk(v.quote)) && (!v.quote_max || quoteOk(v.quote_max));
  const ICON = {
      ok: '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 6.5l2.5 2.5L10 3.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
      warn: '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 1.5l5 9H1z" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M6 5v2.5" stroke="currentColor" stroke-width="1.5"/></svg>',
      bad: '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 3l6 6M9 3l-6 6" stroke="currentColor" stroke-width="1.8"/></svg>',
  };
  const pct = (x) => `${Math.floor(x * 100)}%`;
  // a round tick step (1, 2 or 5 × 10^k) giving at most about `n` intervals up to `max`
  const niceStep = (max, n = 5) => {
    const raw = Math.max(max, 1) / n, mag = 10 ** Math.floor(Math.log10(raw));
    return Math.max(1, [1, 2, 5, 10].map((m) => m * mag).find((v) => v >= raw));
  };
  function auditBadge(rec) {
    const a = rec.audit?.quote;
    const vals = rec.audit?.values || [];
    const icon = ICON;
    if (!a) return `<span class="badge neutral">Not audited</span>`;
    if (a.verdict === "not_found") return `<span class="badge bad">${icon.bad}Quote not found</span>`;
    if (a.verdict === "fuzzy") return `<span class="badge warn">${icon.warn}Near-verbatim ${pct(a.similarity)}</span>`;
    const bad = vals.filter((v) => !valueOk(v)).length;
    if (bad) return `<span class="badge warn">${icon.warn}${bad} value${bad > 1 ? "s" : ""} to check</span>`;
    return verified(paperOf[rec.bibcode]);
  }
  function valueBadge(v, p) {
    if (!v) return "";
    const q = worstQuote(v);
    if (q && q.verdict === "not_found") return `<span class="badge bad">${ICON.bad}Quote not found</span>`;
    if (q && q.verdict === "fuzzy") return `<span class="badge warn">${ICON.warn}Near-verbatim ${pct(q.similarity)}</span>`;
    if (q && q.verdict === "cell_unattributed") return `<span class="badge warn" title="The quote is a single table cell on its page, but its row names neither the star nor the species">${ICON.warn}Table cell, row unchecked</span>`;
    if (!v.in_quote) return `<span class="badge warn">${ICON.warn}Number not in quote</span>`;
    return verified(p);
  }
  const auditLevel = (rec) => {
    const a = rec.audit?.quote;
    if (!a || a.verdict === "not_found") return "bad";
    if (a.verdict === "fuzzy" || !(rec.audit.values || []).every(valueOk)) return "warn";
    return "ok";
  };

  function aggregate(records) {
    const m = new Map();
    for (const r of records) {
      const e = m.get(r.species) || { key: r.species, status: r.status, papers: new Set(), first: r.year, records: [] };
      if (RANK[r.status] < RANK[e.status]) e.status = r.status;
      e.papers.add(r.bibcode);
      if (r.status !== "not_detected") e.first = Math.min(e.first, r.year);
      e.records.push(r);
      m.set(r.species, e);
    }
    return [...m.values()];
  }

  function setActiveNav(route) {
    document.querySelectorAll(".nav a").forEach((a) => a.classList.toggle("active", a.getAttribute("href") === `#/${route}`));
    // on a phone the links scroll sideways: keep the active one in view
    const on = document.querySelector(".nav-links a.active"), bar = on?.parentElement;
    if (on && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = on.offsetLeft - (bar.clientWidth - on.offsetWidth) / 2;
  }

  // ---------- search ----------
  const norm = (s) => String(s).toLowerCase().normalize("NFKD").replace(/[₀-₉]/g, (c) => "0123456789"[c.charCodeAt(0) - 0x2080]).replace(/[\s\-_.^{}$]/g, "").replace("η", "eta");
  const speciesOptions = (selected, prefix = "") => Object.values(A.species).sort((a, b) => a.key.localeCompare(b.key, undefined, { numeric: true }))
    .map((m) => `<option value="${esc(prefix + m.key)}"${m.key === selected ? " selected" : ""}>${esc(m.key)}${m.name ? ` — ${esc(m.name)}` : ""}</option>`).join("");
  const emissionOptions = (selected) => [["any", "Either"], ["thermal", "Thermal"], ["maser", "Maser"]]
    .map(([k, label]) => `<option value="${k}"${k === selected ? " selected" : ""}>${label}</option>`).join("");
  const index = [
    ...A.stars.map((s) => ({ kind: "Star", label: esc(s.name), sub: esc(s.type) + (s.status === "curated" ? "" : " · in curation queue"), href: `#/star/${s.id}`, disabled: s.status !== "curated", terms: [s.name, s.ascii, ...(s.names_seen || []), ...(s.aliases || [])].map(norm) })),
    ...Object.values(A.species).map((m) => ({ kind: "Molecule", label: m.html, sub: esc(m.name || (m.isotopologue ? `isotopologue of ${m.parent}` : "")), href: `#/molecule/${encodeURIComponent(m.key)}`, terms: [m.key, m.parent, m.name].filter(Boolean).map(norm) })),
  ];
  function searchBox(id, placeholder, filter = false) {
    return `<div class="search" role="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
      <input id="${id}" type="search" autocomplete="off" spellcheck="false" placeholder="${esc(placeholder)}" aria-label="${filter ? esc(placeholder) : "Search stars and molecules"}"${filter ? "" : ` aria-controls="${id}-results"`}>
      ${filter ? "" : `<ul class="search-results" id="${id}-results" hidden></ul>`}
    </div>`;
  }
  function wireSearch(id) {
    const input = document.getElementById(id);
    const list = document.getElementById(`${id}-results`);
    let focus = -1;
    const render = () => {
      const q = norm(input.value);
      if (!q) { list.hidden = true; return; }
      const hits = index
        .map((e) => ({ e, score: Math.min(...e.terms.map((t) => (t === q ? 0 : t.startsWith(q) ? 1 : t.includes(q) ? 2 : 9))) }))
        .filter((h) => h.score < 9)
        .sort((a, b) => a.score - b.score || a.e.disabled - b.e.disabled)
        .slice(0, 10);
      focus = -1;
      list.innerHTML = hits.length
        ? hits.map(({ e }) => e.disabled
            ? `<li><span class="disabled"><span class="kind">${e.kind}</span><span>${e.label}</span><span class="sub">${e.sub}</span></span></li>`
            : `<li><a href="${e.href}"><span class="kind">${e.kind}</span><span>${e.label}</span><span class="sub">${e.sub}</span></a></li>`).join("")
        : `<li><span class="disabled"><span class="kind">—</span><span>No star or molecule matches.</span></span></li>`;
      list.hidden = false;
    };
    input.addEventListener("input", render);
    input.addEventListener("focus", render);
    input.addEventListener("keydown", (ev) => {
      const links = [...list.querySelectorAll("a")];
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        ev.preventDefault();
        focus = (focus + (ev.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach((l, i) => l.classList.toggle("focus", i === focus));
      } else if (ev.key === "Enter" && links.length) {
        location.hash = (links[focus] || links[0]).getAttribute("href");
      } else if (ev.key === "Escape") { list.hidden = true; }
    });
    document.addEventListener("click", (ev) => { if (!list.contains(ev.target) && ev.target !== input) list.hidden = true; });
  }

  // ---------- views ----------
  // Cards / List layout of a set of stars, shared by the home and Stars pages; one remembered choice.
  const LAYOUT_KEY = "cse-star-layout";
  const layoutSeg = () => `<div class="seg" role="group" aria-label="Layout" id="layout-seg"><button data-layout="cards">Cards</button><button data-layout="list">List</button></div>`;
  function wireLayout(render, key = LAYOUT_KEY) {
    let layout = "cards";
    try { if (localStorage.getItem(key) === "list") layout = "list"; } catch (_) {}
    const apply = () => {
      render(layout);
      app.querySelectorAll("#layout-seg button").forEach((b) => {
        const on = b.dataset.layout === layout;
        b.classList.toggle("on", on);
        b.setAttribute("aria-pressed", String(on));
      });
      app.querySelectorAll(".star-list tbody tr[data-href]").forEach((tr) => tr.addEventListener("click", (e) => {
        if (!e.target.closest("a, button")) location.hash = tr.dataset.href;
      }));
    };
    app.querySelectorAll("#layout-seg button").forEach((b) => b.addEventListener("click", () => {
      layout = b.dataset.layout;
      try { localStorage.setItem(key, layout); } catch (_) {}
      apply();
    }));
    apply();
  }

  // Pages of a long list (stars, papers, molecules): 20 per page by default, 50 or all; one remembered page size.
  const PAGE_KEY = "cse-page-size";
  const PAGE_SIZES = [20, 50, 0];  // 0: all
  let pageSize = 20;
  try { const n = Number(localStorage.getItem(PAGE_KEY)); if (localStorage.getItem(PAGE_KEY) !== null && PAGE_SIZES.includes(n)) pageSize = n; } catch (_) {}
  // the slice of `list` on the current page; clamps state.page when the list shrinks
  function pageOf(list, state) {
    if (!pageSize) { state.page = 0; return list; }
    const last = Math.max(0, Math.ceil(list.length / pageSize) - 1);
    state.page = Math.min(Math.max(0, state.page), last);
    return list.slice(state.page * pageSize, (state.page + 1) * pageSize);
  }
  function pagerHTML(state, total, noun) {
    if (total <= PAGE_SIZES[0]) return "";
    const pages = pageSize ? Math.ceil(total / pageSize) : 1, p = state.page;
    const from = pageSize ? p * pageSize + 1 : 1, to = pageSize ? Math.min(total, (p + 1) * pageSize) : total;
    const btn = (i, label, attrs = "") => `<button data-page="${i}"${attrs}>${label}</button>`;
    return `<nav class="pager" aria-label="Pages of ${esc(noun)}">
      <span class="small muted">${from}–${to} of ${total} ${esc(noun)}</span>
      ${pages > 1 ? `<div class="seg">${btn(p - 1, "‹", ` aria-label="Previous page"${p === 0 ? " disabled" : ""}`)}${Array.from({ length: pages }, (_, i) =>
        btn(i, i + 1, i === p ? ` class="on" aria-current="page"` : "")).join("")}${btn(p + 1, "›", ` aria-label="Next page"${p === pages - 1 ? " disabled" : ""}`)}</div>` : ""}
      <span class="pager-size small muted">Per page <span class="seg" role="group" aria-label="Per page">${PAGE_SIZES.map((n) =>
        `<button data-size="${n}"${n === pageSize ? ` class="on" aria-pressed="true"` : ` aria-pressed="false"`}>${n || "All"}</button>`).join("")}</span></span>
    </nav>`;
  }
  // `root` holds the list and its pager; it is scrolled back into view when a page change leaves its top off screen
  function wirePager(root, state, rerender) {
    root.querySelectorAll(".pager button").forEach((b) => b.addEventListener("click", () => {
      if (b.dataset.size != null) {
        pageSize = Number(b.dataset.size);
        try { localStorage.setItem(PAGE_KEY, String(pageSize)); } catch (_) {}
        state.page = 0;
      } else state.page = Number(b.dataset.page);
      rerender();
      if (root.getBoundingClientRect().top < 0) root.scrollIntoView({ block: "start" });
    }));
  }

  // "December 16, 2026" from an ISO date, as written (no time-zone shift)
  const longDate = (iso) => new Date(`${iso.slice(0, 10)}T00:00:00Z`).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });

  function viewHome() {

    const plainSp = (k) => sp(k).html.replace(/<sup>(.*?)<\/sup>/g, (_, t) => [...t].map((c) => "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻"["0123456789+-".indexOf(c)] || c).join(""))
      .replace(/<sub>(.*?)<\/sub>/g, (_, t) => [...t].map((c) => "₀₁₂₃₄₅₆₇₈₉"["0123456789".indexOf(c)] || c).join("")).replace(/<[^>]+>/g, "");
    const curated = A.stars.filter((s) => s.status === "curated");
    const queued = A.stars.filter((s) => s.status !== "curated");
    const agg = aggregate(A.records);
    const verified = A.records.filter((r) => auditLevel(r) === "ok").length;
    const papersWith = new Set(A.records.map((r) => r.bibcode)).size;
    const sample = ["SiO", "NH3", "SO2", "HCN", "NO"].filter((k) => A.species[k]);
    // the richest inventories; every star is on the Stars page
    const FEATURED = 12;
    const ranked = curated.map((s) => {
      const recs = A.records.filter((r) => r.star === s.id);
      const det = aggregate(recs).filter((x) => x.status === "detected");
      const fams = FAMILIES.map((f) => [f, det.filter((x) => sp(x.key).family === f).length]).filter(([, n]) => n);
      return { s, det, fams, papers: new Set(recs.map((r) => r.bibcode)).size };
    }).sort((a, b) => b.det.length - a.det.length || b.papers - a.papers || a.s.name.localeCompare(b.s.name));
    const rows = ranked.slice(0, FEATURED);
    const famfill = (fams) => `<div class="famfill" aria-hidden="true">${fams.map(([f, n]) => `<span style="flex:${n};background:${famVar(f)}"></span>`).join("")}</div>`;
    const chipsMini = (det, max) => `<div class="chips-mini">${det.slice(0, max).map((x) => `<span>${sp(x.key).html}</span>`).join("")}${det.length > max ? `<span class="muted">+${det.length - max}</span>` : ""}</div>`;
    const queueHTML = `<div class="eyebrow">In the curation queue</div>
      <div class="queue">${queued.map((s) => `<span class="pill" title="${esc(s.type)}">${esc(s.name)}</span>`).join("")}</div>`;
    const cardsHTML = () => `<div class="grid grid-3">${rows.map(({ s, det, fams, papers }) => `<a class="card pad star-card" href="#/star/${s.id}">
            <div class="star-card-head">${starIcon(s, 40)}<div><div class="eyebrow">${typeHTML(s)}</div>
            <h3 style="margin:4px 0 2px">${esc(s.name)}</h3></div></div>
            <div class="small muted">${det.length} species detected · ${plural(papers, "paper")}</div>
            ${famfill(fams)}
            ${chipsMini(det, 10)}
          </a>`).join("")}
          ${queued.length ? `<div class="card pad" style="background:var(--surface-2)">${queueHTML}</div>` : ""}
        </div>`;
    const listHTML = () => `<div class="card"><div class="table-wrap"><table class="star-list">
          <thead><tr><th>Star</th><th>Type</th><th class="num">Detected</th><th class="num">Papers</th><th>Species detected</th></tr></thead>
          <tbody>${rows.map(({ s, det, fams, papers }) => `<tr data-href="#/star/${s.id}">
            <td><a class="star-list-name" href="#/star/${s.id}">${starIcon(s, 24)}<span>${esc(s.name)}</span></a></td>
            <td class="small muted">${esc(s.type)}</td>
            <td class="num">${det.length}</td>
            <td class="num">${papers}</td>
            <td class="star-list-species">${famfill(fams)}${chipsMini(det, 16)}</td>
          </tr>`).join("")}</tbody>
        </table></div></div>
        ${queued.length ? `<div class="card pad" style="background:var(--surface-2);margin-top:12px">${queueHTML}</div>` : ""}`;
    app.innerHTML = `
      <div class="bleed">${((mode) => {
          const LINES = [["OH", 1.61223, 1], ["OH", 1.66540, 1], ["H2O", 22.23508, 1], ["NH3", 23.69450], ["SiO", 43.12208, 1], ["SiO", 86.84696], ["HCN", 88.63160], ["HCO+", 89.18852],
            ["CS", 97.98095], ["SO", 99.29987], ["13CO", 110.20135], ["CO", 115.27120], ["H2S", 168.76276], ["SiO", 217.10498], ["CO", 230.53800], ["HCN", 265.88643], ["CO", 345.79599]];
          const W = 1200, lo = Math.log(1.3), hi = Math.log(420), X = (f) => 20 + ((W - 40) * (Math.log(f) - lo)) / (hi - lo);
          const rows = ranked.map(({ s, det }) => ({ s, has: new Set(det.map((x) => x.key)) }))
            .filter((r) => LINES.some(([k]) => r.has.has(k))).slice(0, 14);
          const gap = 17, top = 84, H = top + gap * rows.length + 12, N = 420, dx = (W - 40) / N;
          let g = "";
          rows.forEach((r, i) => {
            let seed = 0; for (const c of r.s.id) seed = (seed * 31 + c.charCodeAt(0)) >>> 0;
            const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
            const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
            const peaks = LINES.filter(([k]) => r.has.has(k)).map(([, f, maser]) => ({ x: X(f), a: maser ? 46 + 30 * rnd() : 14 + 30 * rnd(), w: maser ? 1.6 : 3.2 }));
            const yb = top + i * gap;
            let d = `M20,${yb}`;
            for (let j = 0; j <= N; j++) {
              const x = 20 + j * dx; let y = 0.9 * gauss();
              for (const p of peaks) y += p.a * Math.exp(-0.5 * ((x - p.x) / p.w) ** 2);
              d += `L${x.toFixed(1)},${(yb - y).toFixed(1)}`;
            }
            const c = mode === "temp" ? starColor(r.s) : "#ecebe6";
            g += `<a href="#/star/${r.s.id}"><title>${esc(r.s.name)}: peaks at lines of ${[...new Set(LINES.filter(([k]) => r.has.has(k)).map(([k]) => plainSp(k)))].join(", ")}</title>
              <path class="ridge-fill" d="${d}L${W - 20},${yb + 30}L20,${yb + 30}Z"/><path class="ridge" d="${d}" style="stroke:${c};--c:${c}"/></a>`;
          });
          return `<svg class="ridges ${mode}" viewBox="0 0 ${W} ${H}" role="img" aria-label="Stylised spectra of the richest inventories">${g}</svg>`;
        })("temp")}</div><div class="hero hero-under"><h1>What molecules survive around the most massive stars?</h1>
<p class="lede">A curated atlas of refereed molecular detections in circumstellar environments. Every value traces back to a verbatim quote and page in its source paper.</p>
<p class="hero-updated">Last updated: ${longDate(A.generated)}</p>
${searchBox("q", "Search a star or a molecule — try “IRC +10420” or “SiO”")}
<div class="search-hints">Try ${ranked.slice(0, 3).map(({ s }) => s).map((s) => `<a href="#/star/${s.id}">${esc(s.name)}</a>`).join("")}${sample.map((k) => `<a href="#/molecule/${encodeURIComponent(k)}">${sp(k).html}</a>`).join("")}</div><p class="hero-cap">One trace per star, for the richest inventories. Peaks sit at the rest frequencies of lines of species detected around that star, from OH at 1.6 GHz to CO at 345 GHz; their heights are illustrative.</p></div>

      <section>
        <div class="tiles">
          <div class="tile card"><div class="v">${curated.length}</div><div class="l">curated stars</div></div>
          <div class="tile card"><div class="v">${agg.filter((a) => a.status === "detected").length}</div><div class="l">species &amp; isotopologues detected</div></div>
          <div class="tile card"><div class="v">${papersWith}${papersWith < A.papers.length ? `<span class="muted" style="font-size:16px"> / ${A.papers.length}</span>` : ""}</div><div class="l">papers with molecular data</div></div>
          <div class="tile card"><div class="v">${A.records.length ? Math.round((100 * verified) / A.records.length) : 0}%</div><div class="l">of ${A.records.length} records fully verified</div></div>
        </div>
      </section>

      <section>
        <div class="toolbar"><h2 style="margin:0">Richest inventories</h2>
          <div class="toolbar-end">
            ${layoutSeg()}
            <a href="#/stars">All ${curated.length} stars →</a>
            <a href="#/compare">Compare inventories →</a>
          </div>
        </div>
        <div id="star-layout"></div>
        <div class="legend small" style="margin-top:12px">${FAMILIES.map((f) => `<span><span class="fam-swatch" style="background:${famVar(f)}"></span>${f}</span>`).join("")}</div>
      </section>

      <section>
        <h2>How every number is audited</h2>
        <div class="grid grid-3">
          <div class="card pad"><h3>1 · Corpus from ADS</h3><p class="muted small">A saved NASA ADS query selects refereed papers; the query text and the selection decisions are published with the data.</p></div>
          <div class="card pad"><h3>2 · Model extraction</h3><p class="muted small">A language model reads each paper in full and returns structured records; every value carries its own verbatim quote and page. Model, prompt and source are hashed.</p></div>
          <div class="card pad"><h3>3 · Deterministic check</h3><p class="muted small">A script string-matches every quote against the source text and checks that each number appears in its own quote. Anything that fails is flagged, not hidden.</p></div>
        </div>
      </section>`;
    wireSearch("q");
    wireLayout((layout) => { document.getElementById("star-layout").innerHTML = layout === "list" ? listHTML() : cardsHTML(); });
  }

  // Spectral bands for the coverage-aware comparison, in GHz: contiguous, so every located search falls in one or more.
  // In the millimetre they follow the ALMA bands, each widened to the next band's edge across the atmospheric gaps.
  const BANDS = [
    { id: "radio", label: "cm", long: "radio, below 50 GHz", lo: 0, hi: 50 },
    { id: "b2", label: "4–6 mm", long: "50–84 GHz (ALMA Band 2)", lo: 50, hi: 84 },
    { id: "b3", label: "3 mm", long: "84–116 GHz (ALMA Band 3)", lo: 84, hi: 116 },
    { id: "b4", label: "2 mm", long: "116–163 GHz (ALMA Band 4, from 125 GHz)", lo: 116, hi: 163 },
    { id: "b5", label: "1.6 mm", long: "163–211 GHz (ALMA Band 5)", lo: 163, hi: 211 },
    { id: "b6", label: "1.3 mm", long: "211–275 GHz (ALMA Band 6)", lo: 211, hi: 275 },
    { id: "b7", label: "0.8 mm", long: "275–373 GHz (ALMA Band 7)", lo: 275, hi: 373 },
    { id: "submm", label: "sub-mm", long: "373–1000 GHz", lo: 373, hi: 1000 },
    { id: "fir", label: "far-IR", long: "30–300 µm (1–10 THz)", lo: 1000, hi: 10000 },
    { id: "mir", label: "mid-IR", long: "3–30 µm", lo: 10000, hi: 100000 },
    { id: "nir", label: "near-IR", long: "0.9–3 µm", lo: 100000, hi: 333000 },
    { id: "opt", label: "optical", long: "0.3–0.9 µm", lo: 333000, hi: 1000000 },
    { id: "uv", label: "UV", long: "below 0.3 µm", lo: 1000000, hi: Infinity },
  ];
  const inBand = (o, band) => (o.ghz || []).some(([a, b]) => b >= band.lo && a <= band.hi);

  // Compare: chosen stars (or groups of stars by class) side by side, for a chosen set of molecules.
  // Inventories only: what is reported toward each star; within a band, what was searched there.
  function viewCompare() {
    const curated = A.stars.filter((s) => s.status === "curated");
    const byIdC = Object.fromEntries(curated.map((s) => [s.id, s]));
    const P = route.params || new URLSearchParams();
    // an unencoded '+' in a pasted link ('irc-+10420') reads as a space
    const list = (k) => (P.get(k) || "").split(",").map((v) => { try { return decodeURIComponent(v); } catch (_) { return v; } })
      .map((v) => (byIdC[v] || k !== "stars" ? v : v.replace(/ /g, "+"))).filter(Boolean);
    const state = {
      mode: P.get("mode") === "groups" ? "groups" : "stars",
      stars: list("stars").filter((id) => byIdC[id]),
      groups: list("groups"),
      set: P.get("set") || "detected",
      band: P.get("band") || "any",
      iso: P.get("iso") !== "0",
    };
    const grouped = curated.filter(inClassStats);  // stars that count in class groups
    const classes = [...new Set(grouped.map((s) => s.type))].sort((a, b) => grouped.filter((s) => s.type === b).length - grouped.filter((s) => s.type === a).length || a.localeCompare(b));
    state.groups = state.groups.filter((g) => classes.includes(g));
    const MAX = 8;
    const top20 = A.presets?.top20;
    const spx = (k) => A.species[k] || top20?.species.find((x) => x.key === k) || sp(k);

    const urlState = () => {
      const q = new URLSearchParams();
      if (state.mode === "groups") q.set("mode", "groups");
      if (state.stars.length) q.set("stars", state.stars.join(","));
      if (state.groups.length) q.set("groups", state.groups.join(","));
      if (state.set !== "detected") q.set("set", state.set);
      if (state.band !== "any") q.set("band", state.band);
      if (!state.iso) q.set("iso", "0");
      history.replaceState(null, "", `#/compare${q.toString() ? "?" + q : ""}`);
    };

    const band = () => BANDS.find((b) => b.id === state.band);
    // the records that count: all, or (within a band) those linked to a search in the band
    const recsFor = (starIds) => {
      const b = band(), ids = new Set(starIds);
      return A.records.filter((r) => ids.has(r.star) && (!b || (r.observations || []).some((j) => {
        const o = paperOf[r.bibcode].by_star?.[r.star]?.observations?.[j];
        return o && inBand(o, b);
      })));
    };
    const observedIn = (id) => { const b = band(); return !b || searchesOf(id).some(({ o }) => inBand(o, b)); };
    const best = (recs) => {  // species -> star -> {status, papers, maser}
      const m = new Map();
      for (const r of recs) {
        const row = m.get(r.species) || new Map(); m.set(r.species, row);
        const c = row.get(r.star) || { status: r.status, papers: new Set(), maser: true };
        if (RANK[r.status] < RANK[c.status]) c.status = r.status;
        c.papers.add(r.bibcode);
        c.maser = c.maser && emissionOf(r) === "maser";
        row.set(r.star, c);
      }
      return m;
    };

    // columns: stars, or groups (each a set of stars)
    const columns = () => state.mode === "stars"
      ? state.stars.map((id) => ({ id, label: byIdC[id].name, sub: byIdC[id].type, stars: [id], star: byIdC[id] }))
      : state.groups.map((g) => ({ id: g, label: g, stars: grouped.filter((s) => s.type === g).map((s) => s.id) }));

    const rowKeys = (cells) => {
      const keep = (k) => state.iso || !spx(k).isotopologue;
      if (state.set === "top20") return (top20?.species || []).map((x) => x.key).filter(keep);
      if (state.set === "all") return Object.keys(A.species).filter(keep);
      if (state.set.startsWith("family:")) return Object.keys(A.species).filter((k) => spx(k).family === state.set.slice(7)).filter(keep);
      return [...cells.keys()].filter((k) => [...cells.get(k).values()].some((c) => c.status === "detected")).filter(keep);
    };

    const starCell = (k, col, cells) => {
      if (!observedIn(col.id)) return `<td class="cx-cell cx-na"></td>`;
      const c = cells.get(k)?.get(col.id);
      if (!c) {
        if (!band()) return `<td class="cx-cell"></td>`;
        return `<td class="cx-cell" data-tip="${esc(`<b>${spx(k).key}</b> · ${col.label}<br>Observed in ${band().label}, not reported`)}"><span class="glyph observed"></span></td>`;
      }
      const tip = `<b>${esc(spx(k).key)}</b> · ${esc(col.label)}<br>${STATUS_SHORT[c.status]}${c.maser ? " (maser lines only)" : ""}<br><span class='muted'>${[...c.papers].map((b) => esc(paperOf[b].label)).join("; ")}</span>`;
      return `<td class="cx-cell" data-tip="${esc(tip)}"><a href="#/star/${col.id}?species=${encodeURIComponent(k)}">${glyph(c.status)}${c.maser ? `<span class="mz">m</span>` : ""}</a></td>`;
    };
    // a group cell: how many of the group's stars (observed in the band, if one is chosen) report a detection
    const groupCell = (k, col, cells) => {
      const pool = col.stars.filter(observedIn);
      if (!pool.length) return `<td class="cx-cell cx-na"></td>`;
      const row = cells.get(k) || new Map();
      const det = pool.filter((id) => row.get(id)?.status === "detected");
      const other = pool.filter((id) => row.has(id) && row.get(id).status !== "detected");
      if (!det.length && !other.length) return `<td class="cx-cell"></td>`;
      const name = (id) => esc(byIdC[id].name);
      const tip = `<b>${esc(spx(k).key)}</b> · ${esc(col.label)}<br>Detected toward ${det.length} of ${pool.length} star${pool.length === 1 ? "" : "s"}${det.length ? `: ${det.map(name).join(", ")}` : ""}${other.length ? `<br><span class='muted'>Tentative or upper limit only: ${other.map(name).join(", ")}</span>` : ""}`;
      const f = det.length / pool.length;
      return `<td class="cx-cell cx-frac" data-tip="${esc(tip)}"><span class="cx-bar"><span style="width:${Math.max(f * 100, det.length ? 6 : 0)}%"></span></span><span class="cx-k">${det.length}<span class="muted">/${pool.length}</span></span></td>`;
    };

    const matrixHTML = () => {
      const cols = columns();
      if (!cols.length) return "";
      const cells = best(recsFor(cols.flatMap((c) => c.stars)));
      const keys = rowKeys(cells);
      if (!keys.length) return `<div class="empty">No species in this set${band() ? ` within ${esc(band().long)}` : ""}.</div>`;
      const cellFn = state.mode === "stars" ? starCell : groupCell;
      const fams = [...FAMILIES, ...new Set(keys.map((k) => spx(k).family).filter((f) => !FAMILIES.includes(f)))];
      const body = fams.map((f) => {
        const rows = keys.filter((k) => spx(k).family === f).sort((a, b) => spx(a).parent.localeCompare(spx(b).parent) || spx(a).isotopologue - spx(b).isotopologue || a.localeCompare(b));
        if (!rows.length) return "";
        return `<tr class="cx-fam"><th colspan="${cols.length + 1}"><span class="fam-swatch" style="background:${famVar(f)}"></span>${esc(f)}</th></tr>`
          + rows.map((k) => `<tr><th scope="row" class="cx-sp">${A.species[k] ? `<a href="#/molecule/${encodeURIComponent(k)}">${spx(k).html}</a>` : `<span class="muted" title="No record in the atlas">${spx(k).html}</span>`}</th>${cols.map((c) => cellFn(k, c, cells)).join("")}</tr>`).join("");
      }).join("");
      const detCount = (col) => [...cells.values()].filter((row) => col.stars.some((id) => row.get(id)?.status === "detected")).length;
      const head = cols.map((c) => `<th class="cx-col">
          <button class="cx-x" data-remove="${esc(c.id)}" aria-label="Remove ${esc(c.label)}">×</button>
          ${c.star ? `<a class="cx-name" href="#/star/${c.id}">${starIcon(c.star, 22)}<span>${esc(c.label)}</span></a>` : `<span class="cx-name"><span>${esc(c.label)}</span></span>`}
          <div class="cx-sub">${c.star ? esc(c.sub) : `${c.stars.filter(observedIn).length} star${c.stars.filter(observedIn).length === 1 ? "" : "s"}${band() ? ` observed in ${esc(band().label)}` : ""}`} · ${detCount(c)} detected</div>
          ${band() && !c.stars.some(observedIn) ? `<div class="cx-sub">no search in ${esc(band().label)}</div>` : ""}</th>`).join("");
      return `<div class="table-wrap"><table class="cx-matrix"><thead><tr><th></th>${head}</tr></thead><tbody>${body}</tbody></table></div>`;
    };

    // star picker: suggestions show the star (icon, name) and its class; matching by name or alias
    const norm = (t) => (t || "").toLowerCase().normalize("NFKD").replace(/[^a-z0-9+]/g, "");
    const wireStarCombo = (input, listEl) => {
      let items = [], active = -1;
      const open = (on) => { listEl.hidden = !on; input.setAttribute("aria-expanded", String(on)); };
      const show = () => {
        const q = norm(input.value);
        items = curated.filter((s) => !state.stars.includes(s.id))
          .map((s) => {
            const names = [s.name, s.ascii, ...(s.names_seen || []), ...(s.aliases || [])].filter(Boolean);  // names_seen: as the papers write them
            // one letter: the start of the star's own name; two or more: anywhere in any name or alias
            const hit = !q ? s.name : q.length < 2 ? (norm(s.name).startsWith(q) ? s.name : null) : names.find((n) => norm(n).includes(q));
            return hit ? { s, alias: hit !== s.name && hit !== s.ascii ? hit : "", rank: q && norm(s.name).startsWith(q) ? 0 : 1 } : null;
          })
          .filter(Boolean).sort((a, b) => a.rank - b.rank || a.s.name.localeCompare(b.s.name, undefined, { numeric: true })).slice(0, 8);
        active = items.length ? 0 : -1;
        listEl.innerHTML = items.length ? items.map(({ s, alias }, i) => `<li role="option" id="cx-opt-${i}" data-i="${i}" class="${i === active ? "on" : ""}">
            ${starIcon(s, 18)}<span class="cx-opt-name">${esc(s.name)}</span>${alias ? `<span class="cx-opt-alias">${esc(alias)}</span>` : ""}<span class="cx-opt-type">${esc(s.type)}</span></li>`).join("")
          : `<li class="cx-none">No curated star matches</li>`;
        open(true);
        listEl.querySelectorAll("li[data-i]").forEach((li) => li.addEventListener("mousedown", (e) => { e.preventDefault(); choose(+li.dataset.i); }));
      };
      const mark = () => {
        listEl.querySelectorAll("li[data-i]").forEach((li) => li.classList.toggle("on", +li.dataset.i === active));
        input.setAttribute("aria-activedescendant", active >= 0 ? `cx-opt-${active}` : "");
      };
      const choose = (i) => {
        const it = items[i];
        if (!it) return;
        state.stars.push(it.s.id); urlState(); render();
        app.querySelector("#cx-add")?.focus();
      };
      input.addEventListener("input", show);
      input.addEventListener("focus", show);
      input.addEventListener("blur", () => open(false));
      input.addEventListener("keydown", (e) => {
        if (e.key === "ArrowDown" || e.key === "ArrowUp") {
          e.preventDefault();
          if (listEl.hidden) return show();
          if (items.length) active = (active + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length;
          mark();
        } else if (e.key === "Enter") { e.preventDefault(); choose(active); }
        else if (e.key === "Escape") open(false);
      });
    };

    const quickPicks = () => {
      const rank = curated.map((s) => [s, new Set(A.records.filter((r) => r.star === s.id && r.status === "detected").map((r) => r.species)).size]).sort((a, b) => b[1] - a[1]);
      return rank.slice(0, 6).map(([s]) => `<button class="cx-pick" data-add="${s.id}">${starIcon(s, 18)}${esc(s.name)}</button>`).join("");
    };

    const render = () => {
      const isStars = state.mode === "stars";
      const sel = isStars ? state.stars : state.groups;
      app.querySelector("#cx-picker").innerHTML = isStars
        ? `<div class="cx-combo"><input id="cx-add" class="cx-input" role="combobox" aria-expanded="false" aria-controls="cx-suggest" aria-autocomplete="list"
             placeholder="${sel.length ? "Add a star…" : "Choose a star…"}" ${sel.length >= MAX ? "disabled" : ""} autocomplete="off" spellcheck="false">
           <ul id="cx-suggest" class="cx-suggest" role="listbox" hidden></ul></div>`
        : `<select id="cx-add-group" class="cx-input" ${sel.length >= MAX ? "disabled" : ""}><option value="">${sel.length ? "Add a group…" : "Choose a group…"}</option>${classes.filter((g) => !state.groups.includes(g)).map((g) => `<option value="${esc(g)}">${esc(g)} (${grouped.filter((s) => s.type === g).length})</option>`).join("")}</select>`;
      const m = app.querySelector("#cx-matrix");
      if (!sel.length) {
        m.innerHTML = isStars
          ? `<div class="cx-empty"><p>Choose a star to see its inventory, then add others to compare.</p><div class="cx-picks">${quickPicks()}</div></div>`
          : `<div class="cx-empty"><p>Choose a group of stars by class, then add others: each cell counts the stars of the group with a detection.</p><div class="cx-picks">${classes.slice(0, 4).map((g) => `<button class="cx-pick" data-addgroup="${esc(g)}">${esc(g)}</button>`).join("")}</div></div>`;
      } else {
        m.innerHTML = matrixHTML();
      }
      wireTooltips(m);
      app.querySelectorAll("[data-remove]").forEach((b) => b.addEventListener("click", () => {
        const k = isStars ? "stars" : "groups";
        state[k] = state[k].filter((x) => x !== b.dataset.remove); urlState(); render();
      }));
      app.querySelectorAll("[data-add]").forEach((b) => b.addEventListener("click", () => { state.stars.push(b.dataset.add); urlState(); render(); }));
      app.querySelectorAll("[data-addgroup]").forEach((b) => b.addEventListener("click", () => { state.groups.push(b.dataset.addgroup); urlState(); render(); }));
      const add = app.querySelector("#cx-add");
      if (add) wireStarCombo(add, app.querySelector("#cx-suggest"));
      app.querySelector("#cx-add-group")?.addEventListener("change", (e) => { if (e.target.value) { state.groups.push(e.target.value); urlState(); render(); } });
      app.querySelectorAll("#cx-mode button").forEach((b) => b.classList.toggle("on", b.dataset.mode === state.mode));
      app.querySelectorAll("#cx-set button").forEach((b) => b.classList.toggle("on", b.dataset.set === state.set));
      const fam = app.querySelector("#cx-family");
      fam.classList.toggle("on", state.set.startsWith("family:"));
      fam.value = state.set.startsWith("family:") ? state.set.slice(7) : "";
      app.querySelector("#cx-note").innerHTML = (state.mode === "stars"
        ? "A blank cell means no curated paper reports the species for that star; it is not a non-detection."
        : "Each cell counts the group's stars with a detection of the species, out of the group's stars (observed in the band, if one is chosen). Counts of stars, not values: quantities are not compared across papers.")
        + (band() ? ` Within ${esc(band().long)}: only records from searches in the band; a ring means the star was observed there and the species not reported.` : "")
        + (state.set === "top20" && top20 ? ` Top 20: Splatalogue's list (as in the ALMA OT), retrieved ${esc(top20.retrieved)}; greyed species have no record in the atlas.` : "");
    };

    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Compare</div>
      <div class="toolbar"><h1 style="margin:0">Compare</h1>
        <div class="seg" id="cx-mode" role="group" aria-label="Compare"><button data-mode="stars">Stars</button><button data-mode="groups">Groups</button></div></div>
      <div class="cx-bar-top">
        <div id="cx-picker"></div>
        <div class="cx-controls">
          <div class="seg" id="cx-set" role="group" aria-label="Molecules"><button data-set="detected">Detected</button><button data-set="all">All</button>${top20 ? `<button data-set="top20" title="Splatalogue's Top 20 list">Top 20</button>` : ""}</div>
          <select id="cx-family" class="cx-input cx-small" aria-label="Molecules by family"><option value="">By family…</option>${FAMILIES.map((f) => `<option value="${esc(f)}">${esc(f)}</option>`).join("")}</select>
          <select id="cx-band" class="cx-input cx-small" aria-label="Spectral band"><option value="any">Any wavelength</option>${BANDS.map((b) => `<option value="${b.id}"${state.band === b.id ? " selected" : ""}>${esc(b.label)} · ${esc(b.long)}</option>`).join("")}</select>
          <label class="cx-toggle"><input type="checkbox" id="cx-iso"${state.iso ? " checked" : ""}> Isotopologues</label>
        </div>
      </div>
      <div id="cx-matrix"></div>
      <div class="cx-legend small"><span>${glyph("detected")}Detected</span><span>${glyph("tentative")}Tentative</span><span>${glyph("not_detected")}Upper limit</span><span><span class="mz">m</span> Maser lines only</span></div>
      <p class="small muted" id="cx-note"></p>`;
    app.querySelectorAll("#cx-mode button").forEach((b) => b.addEventListener("click", () => { state.mode = b.dataset.mode; urlState(); render(); }));
    app.querySelectorAll("#cx-set button").forEach((b) => b.addEventListener("click", () => { state.set = b.dataset.set; urlState(); render(); }));
    app.querySelector("#cx-family").addEventListener("change", (e) => { state.set = e.target.value ? `family:${e.target.value}` : "detected"; urlState(); render(); });
    app.querySelector("#cx-band").addEventListener("change", (e) => { state.band = e.target.value; urlState(); render(); });
    app.querySelector("#cx-iso").addEventListener("change", (e) => { state.iso = e.target.checked; urlState(); render(); });
    render();
  }

  // where a star's class comes from (pipeline/classify.py): the paper, a cited spectral type, or SIMBAD
  function classSourceHTML(s) {
    const src = s.type_source || {};
    const why = src.from === "paper" ? `as the paper describes it: ${esc((src.reason || "").replace(/\.\s*$/, ""))}`
      : src.from === "spectral_type" ? `from the cited spectral type <b>${esc(src.value)}</b> (${esc(paperOf[src.bibcode]?.label || src.bibcode || "")})`
      : src.from === "simbad" ? `from SIMBAD (object type ${esc(src.otype || "")})` : "no class given by the papers or SIMBAD";
    // "Evolved massive star" is the atlas's placeholder, not a SIMBAD class
    const simbad = src.from !== "simbad" && s.simbad_type && s.simbad_type !== s.type && s.simbad_type !== "Evolved massive star"
      ? ` SIMBAD lists ${esc(s.simbad_type)}.` : "";
    return `<p class="small muted" style="margin:8px 0 0">Class ${why}.${simbad}</p>`;
  }

  // ---------- sky map ----------
  const sexa = (v, hours) => {  // "10 45 03.54" -> degrees
    const m = String(v || "").trim().match(/^([+-]?)(\d+)\s+(\d+)\s+([\d.]+)/);
    if (!m) return null;
    const deg = (+m[2] + m[3] / 60 + m[4] / 3600) * (hours ? 15 : 1);
    return m[1] === "-" ? -deg : deg;
  };
  // J2000 equatorial to Galactic (degrees), with the IAU north Galactic pole and l of the north celestial pole.
  const D2R = Math.PI / 180;
  function toGalactic(ra, dec) {
    const [ap, dp, lncp] = [192.85948 * D2R, 27.12825 * D2R, 122.93192 * D2R];
    const a = ra * D2R, d = dec * D2R;
    const sb = Math.sin(dp) * Math.sin(d) + Math.cos(dp) * Math.cos(d) * Math.cos(a - ap);
    const b = Math.asin(sb);
    const y = Math.cos(d) * Math.sin(a - ap), x = Math.cos(dp) * Math.sin(d) - Math.sin(dp) * Math.cos(d) * Math.cos(a - ap);
    const l = (lncp - Math.atan2(y, x)) / D2R;
    return { l: ((l % 360) + 360) % 360, b: b / D2R };
  }
  // Aitoff projection, l = 0 at the centre and increasing to the left (as on the sky)
  function aitoff(l, b) {
    const lam = -((((l + 180) % 360) + 360) % 360 - 180) * D2R, phi = b * D2R;
    const al = Math.acos(Math.cos(phi) * Math.cos(lam / 2));
    const k = al < 1e-9 ? 1 : al / Math.sin(al);
    return [2 * Math.cos(phi) * Math.sin(lam / 2) * k, Math.sin(phi) * k];  // x in [-π, π], y in [-π/2, π/2]
  }
  // A label next to a dot of radius r at (x, y): right, left, above or below, whichever is free of the labels
  // in `placed` (boxes, updated); if none is, stepped down with a leader line to the dot.
  // `bounds` [x0, y0, x1, y1]: the label stays inside the plot
  function placeLabel(placed, x, y, r, name, cls = "sky-label", bounds = [-Infinity, -Infinity, Infinity, Infinity]) {
    const w = 7 * name.length, R = r + 4;
    const box = (lx, ly, an) => { const x0 = an === "start" ? lx : an === "end" ? lx - w : lx - w / 2; return [x0, ly - 10, x0 + w, ly + 3]; };
    const inside = (b) => b[0] >= bounds[0] && b[1] >= bounds[1] && b[2] <= bounds[2] && b[3] <= bounds[3];
    const free = (b) => inside(b) && !placed.some((o) => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
    let pick = [[x + R, y + 4, "start"], [x - R, y + 4, "end"], [x, y - R - 2, "middle"], [x, y + R + 11, "middle"]].find(([lx, ly, an]) => free(box(lx, ly, an)));
    let lead = "";
    if (!pick) {
      // stepped below the dot, on whichever side fits, with a leader line
      const side = x + R + w <= bounds[2] ? 1 : -1, an = side > 0 ? "start" : "end";
      let ly = y + R + 11;
      while (!free(box(x + side * R, ly, an)) && ly < y + 400) ly += 13;
      pick = [x + side * R, ly, an];
      lead = `<line class="sky-lead" x1="${x.toFixed(1)}" y1="${(y + r).toFixed(1)}" x2="${(x + side * (R - 2)).toFixed(1)}" y2="${(ly - 4).toFixed(1)}"/>`;
    }
    const [lx, ly, an] = pick;
    placed.push(box(lx, ly, an));
    return `${lead}<text class="${cls}" x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="${an}">${esc(name)}</text>`;
  }
  // All-sky map of stars with coordinates. Colour as the star icons, area by species detected.
  function skyMapSVG(list) {
    const W = 720, H = 372, cx = W / 2 - 12, cy = 176, sx = (W / 2 - 40) / Math.PI, sy = sx;
    const P = (l, b) => { const [x, y] = aitoff(l, b); return [cx + x * sx, cy - y * sy]; };
    const line = (pts) => pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`).join("");
    const range = (a, z, st) => Array.from({ length: Math.round((z - a) / st) + 1 }, (_, i) => a + i * st);
    let g = "";
    const placed = [];  // boxes of the map's own text, kept free of star labels
    const note = (cls, x, y, text, html = esc(text)) => { placed.push([x, y - 10, x + 7 * text.length, y + 3]); return `<text class="${cls}" x="${x.toFixed(1)}" y="${y.toFixed(1)}">${html}</text>`; };
    g += `<path class="sky-bg" d="${line(range(-90, 90, 3).map((b) => P(180.0001, b)).concat(range(90, -90, -3).map((b) => P(179.9999, b))))}Z"/>`;
    for (const b of [-60, -30, 30, 60]) g += `<path class="gridline" d="${line(range(0.0001, 359.9999, 360 / 120).map((l) => P(l, b)))}"/>`;
    for (const l of [60, 120, 240, 300]) g += `<path class="gridline" d="${line(range(-90, 90, 3).map((b) => P(l, b)))}"/>`;
    g += `<path class="sky-plane" d="${line(range(0.0001, 359.9999, 3).map((l) => P(l, 0)))}"/>`;
    // celestial equator, split where it crosses the map edge at l = 180
    const wrap = (l) => ((l + 180) % 360 + 360) % 360 - 180;
    const eq = range(0, 360, 1).map((ra) => { const d = toGalactic(ra, 0); return { lw: wrap(d.l), p: P(d.l, d.b) }; });
    let seg = [], eqPath = "";
    eq.forEach(({ lw, p }, i) => {
      if (i && Math.abs(lw - eq[i - 1].lw) > 180) { eqPath += line(seg); seg = []; }
      seg.push(p);
    });
    eqPath += line(seg);
    g += `<path class="sky-eq" d="${eqPath}"/>`;
    const eqLab = P(toGalactic(97, 0).l, toGalactic(97, 0).b);
    g += note("sky-note", eqLab[0] + 6, eqLab[1] - 4, "Dec 0°");
    // longitudes labelled above the plane, away from the stars crowding it; latitudes at the right edge
    for (const l of [0, 60, 120, 240, 300]) { const [x, y] = P(l, 18); g += note("axis-label", x + 3, y, `l ${l}°`, `<tspan font-style="italic">l</tspan> ${l}°`); }
    for (const b of [-60, -30, 0, 30, 60]) { const [x, y] = P(180.001, b); g += note("axis-label", x + 5, y + 4, `${b > 0 ? "+" : b < 0 ? "−" : ""}${Math.abs(b)}°`); }
    for (const [name, l, b] of [["LMC", 280.47, -32.89], ["SMC", 302.81, -44.33]]) {
      const [x, y] = P(l, b); g += note("sky-note", x + 10, y + 16, name);
    }
    const pts = list.map((r) => ({ r, ...toGalactic(r.ra, r.dec) })).sort((a, b) => b.r.n - a.r.n);  // big under small
    const rad = (n) => 3.2 + 2.1 * Math.sqrt(n);
    const labelled = new Set(pts.filter((q) => q.r.n > 0).slice(0, 8).map((q) => q.r.s.id));
    let dots = "", labels = "";
    for (const q of pts) {
      const [x, y] = P(q.l, q.b), { s, n } = q.r, c = starColor(s);
      const tip = `<b>${esc(s.name)}</b><br>${esc(s.type)}<br>${plural(n, "species")} detected<br><span class="muted">l ${q.l.toFixed(1)}°, b ${q.b >= 0 ? "+" : "−"}${Math.abs(q.b).toFixed(1)}°</span>`;
      dots += `<a href="#/star/${s.id}" data-tip="${esc(tip)}" aria-label="${esc(s.name)}"><circle class="sky-star" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad(n).toFixed(1)}" style="fill:${c}"/><circle class="hit" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${Math.max(rad(n), 9).toFixed(1)}"/></a>`;
      if (labelled.has(s.id)) labels += placeLabel(placed, x, y, rad(n), s.name, "sky-label", [0, 0, W, H - 16]);
    }
    const nMax = Math.max(1, ...list.map((r) => r.n));
    g += sizeKey(6, 22, [...new Set([1, 10, nMax].filter((v) => v <= nMax))], rad, "Species detected", "sky-star sky-key");
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="All-sky map of the stars in Galactic coordinates">${g}${dots}${labels}
      <text class="axis-title" x="${cx}" y="${H - 4}" text-anchor="middle">Galactic coordinates, Aitoff projection: l = 0° at the centre, increasing to the left</text></svg>`;
  }

  function viewStars() {
    // one value per parameter, as on the cards: the first numeric value the papers give (not combined across papers)
    const firstParam = (s, k) => (s.params || []).find((p) => p.param === k && typeof p.numeric === "number");
    const nValues = (s, k) => (s.params || []).filter((p) => p.param === k).length;
    // a reported mass as an interval, read from its value and limit
    const massInterval = (p) => {
      const r = String(p.value).match(/(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)/);
      if (p.limit === "upper") return [-Infinity, p.numeric];
      if (p.limit === "lower") return [p.numeric, Infinity];
      return r ? [+r[1], +r[2]] : [p.numeric, p.numeric];
    };
    const searched = new Set(A.papers.flatMap((p) => Object.entries(p.by_star || {}).filter(([, v]) => (v.observations || []).length).map(([id]) => id)));
    const rows = A.stars.map((s) => {
      const recs = A.records.filter((r) => r.star === s.id);
      const det = aggregate(recs).filter((a) => a.status === "detected");
      return {
        s, recs, n: det.length, papers: new Set(recs.map((r) => r.bibcode)).size,
        terms: [s.name, s.ascii, s.id, s.type, ...(s.names_seen || []), ...(s.aliases || [])].filter(Boolean).map(norm),
        te: firstParam(s, "teff"), lu: firstParam(s, "luminosity"), di: firstParam(s, "distance"),
        masses: (s.params || []).filter((p) => (p.param === "initial_mass" || p.param === "current_mass") && typeof p.numeric === "number"),
        maser: recs.some((r) => emissionOf(r) !== "thermal"), search: searched.has(s.id),
        fams: new Set(det.map((a) => sp(a.key).family)), ra: sexa(s.ra, true), dec: sexa(s.dec, false),
      };
    });
    const P = route.params || new URLSearchParams();
    const inventory = chemistry.readQuery(P, A.species);
    const f = {
      q: P.get("q") || "", cls: P.get("class") || "", sp: P.get("sp") || "", fam: P.get("family") || "",
      mmin: P.get("mmin") || "", mmax: P.get("mmax") || "", nomass: P.get("nomass") === "1",
      det: P.get("det") !== "0", maser: P.get("maser") === "1", search: P.get("search") === "1",
    };
    const massActive = () => f.mmin !== "" || f.mmax !== "";
    const massMatches = (r) => {
      const lo = f.mmin === "" ? -Infinity : +f.mmin, hi = f.mmax === "" ? Infinity : +f.mmax;
      return r.masses.filter((p) => { const [a, b] = massInterval(p); return b >= lo && a <= hi; });
    };
    const keep = (r) => (!f.cls || r.s.type === f.cls)
      && (!norm(f.q) || r.terms.some((t) => t.includes(norm(f.q))))
      && (!f.sp || (f.sp === "none" ? !r.s.sp_class : r.s.sp_class === f.sp))
      && (!f.fam || r.fams.has(f.fam))
      && (!f.det || r.n > 0) && (!f.maser || r.maser) && (!f.search || r.search)
      && chemistry.matchesInventory(r.recs, inventory.rules, inventory.emission)
      && (!massActive() || massMatches(r).length > 0 || (f.nomass && !r.masses.length));
    const fmt = { te: (p) => `${Math.round(p.numeric).toLocaleString("en-US").replace(/,/g, " ")} K`, lu: (p) => p.numeric.toFixed(2), di: (p) => `${+p.numeric.toPrecision(2)} kpc` };
    const PK = { te: "teff", lu: "luminosity", di: "distance" };
    const massText = (r) => {
      const list = massActive() ? massMatches(r) : r.masses.slice(0, 1);
      return list.map((p) => `${esc(p.value)} M☉ <span class="muted">(${esc(p.param === "initial_mass" ? "initial" : "current")}, ${esc(paperOf[p.bibcode]?.label || p.bibcode)})</span>`).join("; ");
    };
    const matchingRecords = (r) => inventory.rules.map((rule) => `<a class="inventory-match" href="#/star/${encodeURIComponent(r.s.id)}?species=${encodeURIComponent(rule.species)}" title="${esc(STATUS_SHORT[rule.status])}; open the source records">${glyph(rule.status)}${sp(rule.species).html} <span class="muted">${STATUS_SHORT[rule.status]}</span></a>`).join("");
    const card = (r) => {
      const { s, n, te, lu, di } = r;
      const facts = [te && `T<sub>eff</sub> ${fmt.te(te)}`, lu && `log L ${fmt.lu(lu)}`, di && fmt.di(di)].filter(Boolean);
      const title = s.status === "curated" && inventory.rules.length ? `<a href="#/star/${s.id}">${esc(s.name)}</a>` : esc(s.name);
      const body = `<div class="star-card-head">${starIcon(s, 44)}<div><div class="eyebrow">${typeHTML(s)}</div><h3 style="margin:4px 0 2px">${title}</h3></div></div>
        <div class="small muted" style="margin-top:10px">${s.status === "curated" ? `${n} species detected${facts.length ? " · " + facts.join(" · ") : ""}` : "In curation queue"}</div>
        ${massActive() ? `<div class="small" style="margin-top:6px">${r.masses.length ? `Mass ${massText(r)}` : `<span class="muted">No mass reported</span>`}</div>` : ""}
        ${inventory.rules.length ? `<div class="inventory-matches small">${matchingRecords(r)}</div>` : ""}`;
      // Cards with record links use a separate title link to avoid nesting anchors.
      if (s.status === "curated" && inventory.rules.length) return `<div class="card pad star-card">${body}</div>`;
      return s.status === "curated" ? `<a class="card pad star-card" href="#/star/${s.id}">${body}</a>` : `<div class="card pad" style="opacity:.65">${body}</div>`;
    };
    const COLS = [
      { k: "name", label: "Star", val: (r) => (r.s.ascii || r.s.name).replace(/^[^\p{L}\p{N}]+/u, "") },  // "[FMR2006] 15" sorts under F
      { k: "type", label: "Class", val: (r) => r.s.type },
      { k: "n", label: "Detected", num: true, desc: true, val: (r) => r.n },
      { k: "papers", label: "Papers", num: true, desc: true, val: (r) => r.papers },
      { k: "te", label: "T<sub>eff</sub>", num: true, desc: true, val: (r) => r.te?.numeric },
      { k: "lu", label: "log L/L<sub>☉</sub>", num: true, desc: true, val: (r) => r.lu?.numeric },
      { k: "di", label: "Distance", num: true, val: (r) => r.di?.numeric },
      { k: "ra", label: "RA", num: true, hidden: true, val: (r) => r.ra },
      { k: "dec", label: "Dec", num: true, hidden: true, val: (r) => r.dec },
    ];
    const sort = { k: COLS.some((c) => c.k === P.get("order")) ? P.get("order") : "name", dir: 1 };
    sort.dir = COLS.find((c) => c.k === sort.k).desc ? -1 : 1;
    const sorted = (list) => {
      const col = COLS.find((c) => c.k === sort.k);
      return [...list].sort((a, b) => {
        const x = col.val(a), y = col.val(b);
        if (x == null || y == null) return (x == null) - (y == null);  // missing values last, either direction
        return sort.dir * (col.num ? x - y : String(x).localeCompare(String(y), undefined, { numeric: true }));
      });
    };
    const paramCell = (r, k) => {
      const p = r[k];
      if (!p) return `<td class="num muted">—</td>`;
      const more = nValues(r.s, PK[k]) - 1;
      const src = `${paperOf[p.bibcode]?.label || p.bibcode}${p.cited ? `, citing ${p.cited}` : ""}${more > 0 ? `; ${plural(more, "other value")} on the star page` : ""}`;
      return `<td class="num" title="${esc(src)}">${fmt[k](p)}${more > 0 ? `<span class="muted small"> +${more}</span>` : ""}</td>`;
    };
    const listHTML = (list) => `<div class="card"><div class="table-wrap"><table class="star-list">
        <thead><tr>${COLS.filter((c) => !c.hidden).map((c) => `<th class="${c.num ? "num" : ""}" aria-sort="${sort.k === c.k ? (sort.dir > 0 ? "ascending" : "descending") : "none"}"><button class="sort" data-sort="${c.k}">${c.label}${sort.k === c.k ? (sort.dir > 0 ? " ▲" : " ▼") : ""}</button></th>`).join("")}${massActive() ? "<th>Mass (matching values)</th>" : ""}${inventory.rules.length ? "<th>Matching records</th>" : ""}</tr></thead>
        <tbody>${sorted(list).map((r) => `<tr${r.s.status === "curated" ? ` data-href="#/star/${r.s.id}"` : ""}>
          <td>${r.s.status === "curated" ? `<a class="star-list-name" href="#/star/${r.s.id}">${starIcon(r.s, 24)}<span>${esc(r.s.name)}</span></a>` : `<span class="star-list-name">${starIcon(r.s, 24)}<span>${esc(r.s.name)}</span></span>`}</td>
          <td class="small muted">${typeHTML(r.s)}</td>
          <td class="num">${r.n}</td>
          <td class="num">${r.papers}</td>
          ${paramCell(r, "te")}${paramCell(r, "lu")}${paramCell(r, "di")}
          ${massActive() ? `<td class="small">${r.masses.length ? massText(r) : `<span class="muted">none reported</span>`}</td>` : ""}
          ${inventory.rules.length ? `<td class="small"><div class="inventory-matches">${matchingRecords(r)}</div></td>` : ""}
        </tr>`).join("")}</tbody></table></div></div>`;
    const count = (pred) => rows.filter(pred).length;
    const opt = (v, label, cur) => `<option value="${esc(v)}"${v === cur ? " selected" : ""}>${label}</option>`;
    const classes = [...new Set(rows.map((r) => r.s.type))].sort();
    const spClasses = ["O", "B", "A", "F", "G", "K", "M"].filter((c) => rows.some((r) => r.s.sp_class === c));
    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Stars</div>
      <div class="toolbar"><h1 style="margin:0">Stars</h1>${layoutSeg()}</div>
      <p class="lede" style="margin:10px 0 18px">Curated stars${A.stars.some((s) => s.status !== "curated") ? " and the curation queue" : ""}. Stellar parameters come from the curated papers, each cited with its paper (and the work it adopts them from). A star with several reported values shows the first here and all of them, with their papers, on its page.</p>
      <div style="max-width:520px;margin-bottom:26px">${searchBox("sq", "Filter stars…", true)}</div>
      <div class="filters card pad" id="star-filters">
        <label>Class <select id="f-class">${opt("", `All (${rows.length})`, f.cls)}${classes.map((c) => opt(c, `${esc(c)} (${count((r) => r.s.type === c)})`, f.cls)).join("")}</select></label>
        <label>Spectral class <select id="f-sp">${opt("", "Any", f.sp)}${spClasses.map((c) => opt(c, `${c} (${count((r) => r.s.sp_class === c)})`, f.sp)).join("")}${opt("none", `No spectral type (${count((r) => !r.s.sp_class)})`, f.sp)}</select></label>
        <label>Family detected <select id="f-family">${opt("", "Any", f.fam)}${FAMILIES.filter((fa) => rows.some((r) => r.fams.has(fa))).map((fa) => opt(fa, `${esc(fa)} (${count((r) => r.fams.has(fa))})`, f.fam)).join("")}</select></label>
        <label>Mass (M☉) <input id="f-mmin" type="number" min="0" step="any" placeholder="min" value="${esc(f.mmin)}"> – <input id="f-mmax" type="number" min="0" step="any" placeholder="max" value="${esc(f.mmax)}"></label>
        <label class="check"><input id="f-nomass" type="checkbox"${f.nomass ? " checked" : ""}> also stars with no mass reported</label>
        <label class="check"><input id="f-det" type="checkbox"${f.det ? " checked" : ""}> with detections</label>
        <label class="check"><input id="f-maser" type="checkbox"${f.maser ? " checked" : ""}> with masers</label>
        <label class="check"><input id="f-search" type="checkbox"${f.search ? " checked" : ""}> with a recorded search</label>
        <span class="filters-end"><span id="f-count" class="small"></span> <button id="f-clear" class="link-button small">Clear</button></span>
      </div>
      <p class="small muted" style="margin:6px 0 18px">Mass: a star matches if any paper reports a value in the range (an upper or lower limit, or a range, counts if it overlaps); the matching values are shown with their papers. Values are not combined across papers.</p>
      <details class="card pad inventory-search" id="inventory-search"${inventory.rules.length ? " open" : ""}>
        <summary>Search by molecular inventory</summary>
        <p class="small muted">All conditions must match, together with the filters above. Status is the best reported status across papers for the selected emission: a detection takes precedence over a tentative result or a non-detection. “Not detected” requires an explicit non-detection record. Isotopologues are selected individually.</p>
        <div class="cx-controls inventory-actions">
          <label class="small">Emission <select id="inventory-emission" class="cx-input cx-small">${emissionOptions(inventory.emission)}</select></label>
          <button class="link-button small" id="inventory-example-both">Try SiO + H₂O detections</button>
          <button class="link-button small" id="inventory-example-limit">Try CO detected + HCN not detected</button>
        </div>
        <div id="inventory-rules"></div>
        <div class="cx-controls inventory-actions"><button class="cx-pick" id="inventory-add">+ Add condition</button><button class="link-button small" id="inventory-clear">Clear molecular conditions</button></div>
      </details>
      <div id="stars-curated"></div>
      <div id="stars-queued-wrap"></div>`;
    let layout = "cards";
    const urlState = () => {
      const q = new URLSearchParams();
      if (f.q) q.set("q", f.q);
      if (f.cls) q.set("class", f.cls);
      if (f.sp) q.set("sp", f.sp);
      if (f.fam) q.set("family", f.fam);
      if (f.mmin !== "") q.set("mmin", f.mmin);
      if (f.mmax !== "") q.set("mmax", f.mmax);
      for (const k of ["nomass", "maser", "search"]) if (f[k]) q.set(k, "1");
      if (!f.det) q.set("det", "0");
      if (inventory.rules.length) q.set("inventory", JSON.stringify(inventory.rules));
      if (inventory.emission !== "any") q.set("emission", inventory.emission);
      if (sort.k !== "name") q.set("order", sort.k);
      const qs = q.toString();
      history.replaceState(null, "", `#/stars${qs ? "?" + qs : ""}`);
    };
    const pages = { curated: { page: 0 }, queued: { page: 0 } };
    const render = (lay = layout) => {
      layout = lay;
      const shown = rows.filter(keep);
      const curated = sorted(shown.filter((r) => r.s.status === "curated")), queued = sorted(shown.filter((r) => r.s.status !== "curated"));
      const body = (list, state) => {
        if (!list.length) return `<div class="empty">No star matches these filters.</div>`;
        const page = pageOf(list, state);  // listHTML sorts again; the page is already in order
        return (layout === "list" ? listHTML(page) : `<div class="grid grid-3">${page.map(card).join("")}</div>`) + pagerHTML(state, list.length, "stars");
      };
      const cur = document.getElementById("stars-curated"), que = document.getElementById("stars-queued-wrap");
      cur.innerHTML = body(curated, pages.curated);
      que.innerHTML = queued.length ? `<h2 style="margin-top:34px">Curation queue</h2>${body(queued, pages.queued)}` : "";
      wirePager(cur, pages.curated, render);
      wirePager(que, pages.queued, render);
      document.getElementById("f-count").textContent = `${shown.length} of ${rows.length} stars`;
      app.querySelectorAll(".star-list button.sort").forEach((b) => b.addEventListener("click", () => {
        const col = COLS.find((c) => c.k === b.dataset.sort);
        sort.dir = sort.k === col.k ? -sort.dir : col.desc ? -1 : 1;
        sort.k = col.k;
        pages.curated.page = pages.queued.page = 0;
        urlState(); render();
      }));
      app.querySelectorAll(".star-list tbody tr[data-href]").forEach((tr) => tr.addEventListener("click", (e) => {
        if (!e.target.closest("a, button")) location.hash = tr.dataset.href;
      }));
    };
    const read = () => {
      const v = (id) => document.getElementById(id);
      Object.assign(f, { cls: v("f-class").value, sp: v("f-sp").value, fam: v("f-family").value, mmin: v("f-mmin").value, mmax: v("f-mmax").value,
        nomass: v("f-nomass").checked, det: v("f-det").checked, maser: v("f-maser").checked, search: v("f-search").checked });
      pages.curated.page = pages.queued.page = 0;
      urlState(); render();
    };
    app.querySelectorAll("#star-filters select, #star-filters input").forEach((el) => el.addEventListener(el.type === "number" ? "input" : "change", read));
    const input = document.getElementById("sq");
    input.value = f.q;
    input.addEventListener("input", () => {
      f.q = input.value;
      pages.curated.page = pages.queued.page = 0;
      urlState(); render();
    });
    const updateInventory = () => {
      pages.curated.page = pages.queued.page = 0;
      urlState(); render();
    };
    const renderRules = () => {
      const box = document.getElementById("inventory-rules");
      box.innerHTML = inventory.rules.length ? inventory.rules.map((rule, i) => `<div class="inventory-rule">
        <span class="small muted">${i ? "and" : "Find stars with"}</span>
        <label class="sr-only" for="inventory-species-${i}">Molecule for condition ${i + 1}</label>
        <select class="cx-input inventory-species" id="inventory-species-${i}" data-rule="${i}">${speciesOptions(rule.species)}</select>
        <label class="sr-only" for="inventory-status-${i}">Status for condition ${i + 1}</label>
        <select class="cx-input cx-small inventory-status" id="inventory-status-${i}" data-rule="${i}">${Object.keys(STATUS_SHORT).map((st) => `<option value="${st}"${st === rule.status ? " selected" : ""}>${STATUS_SHORT[st]}</option>`).join("")}</select>
        <button class="link-button small" data-remove-rule="${i}" aria-label="Remove condition ${i + 1}">Remove</button>
      </div>`).join("") : `<p class="small muted">Add a molecule and its reported status, or choose an example above.</p>`;
      box.querySelectorAll("select").forEach((el) => el.addEventListener("change", () => {
        inventory.rules[+el.dataset.rule][el.classList.contains("inventory-species") ? "species" : "status"] = el.value;
        updateInventory();
      }));
      box.querySelectorAll("[data-remove-rule]").forEach((b) => b.addEventListener("click", () => {
        inventory.rules.splice(+b.dataset.removeRule, 1); renderRules(); updateInventory();
      }));
    };
    document.getElementById("inventory-add").addEventListener("click", () => {
      const key = A.species.CO ? "CO" : Object.keys(A.species)[0];
      if (!key) return;
      inventory.rules.push({ species: key, status: "detected" });
      renderRules(); updateInventory();
      document.getElementById(`inventory-species-${inventory.rules.length - 1}`).focus();
    });
    document.getElementById("inventory-emission").addEventListener("change", (e) => { inventory.emission = e.target.value; updateInventory(); });
    const resetInventory = () => {
      inventory.rules = []; inventory.emission = "any";
      document.getElementById("inventory-emission").value = "any"; renderRules();
    };
    document.getElementById("inventory-clear").addEventListener("click", () => { resetInventory(); updateInventory(); });
    const example = (rules) => {
      inventory.rules = rules.filter((rule) => A.species[rule.species]);
      inventory.emission = "any";
      document.getElementById("inventory-emission").value = "any";
      renderRules(); updateInventory();
    };
    document.getElementById("inventory-example-both").addEventListener("click", () => example([{ species: "SiO", status: "detected" }, { species: "H2O", status: "detected" }]));
    document.getElementById("inventory-example-limit").addEventListener("click", () => example([{ species: "CO", status: "detected" }, { species: "HCN", status: "not_detected" }]));
    renderRules();
    document.getElementById("f-clear").addEventListener("click", () => {
      Object.assign(f, { q: "", cls: "", sp: "", fam: "", mmin: "", mmax: "", nomass: false, det: false, maser: false, search: false });
      input.value = "";
      resetInventory();
      app.querySelectorAll("#star-filters select").forEach((el) => { el.value = ""; });
      app.querySelectorAll("#star-filters input").forEach((el) => { if (el.type === "checkbox") el.checked = false; else el.value = ""; });
      pages.curated.page = pages.queued.page = 0;
      urlState(); render();
    });
    wireLayout(render);
  }

  function inventoryHTML(agg) {
    return `<div class="inventory">${FAMILIES.map((f) => {
      const items = agg.filter((a) => sp(a.key).family === f).sort((a, b) => RANK[a.status] - RANK[b.status] || a.first - b.first);
      if (!items.length) return "";
      return `<div class="fam-row">
        <div class="fam-label"><span class="fam-swatch" style="background:${famVar(f)}"></span>${f}</div>
        <div class="chips">${items.map((a) => `
          <button class="chip ${a.status}" style="--fam:${famVar(f)}" data-species="${esc(a.key)}" aria-pressed="false"
            title="${esc(STATUS[a.status])} · ${a.papers.size} paper${a.papers.size > 1 ? "s" : ""}">
            <span class="f">${sp(a.key).html}</span>
            <span class="s">${glyph(a.status)}${a.papers.size} paper${a.papers.size > 1 ? "s" : ""}</span>
          </button>`).join("")}</div>
      </div>`;
    }).join("")}</div>`;
  }

  // Detection history of one star: inventory growth (one bar per paper) and a species x paper matrix.
  // Inventories only: counts of species reported, never quantities compared across papers.
  function historyPapers(agg) {
    const bibs = [...new Set(agg.flatMap((a) => a.records.map((r) => r.bibcode)))];
    return bibs.map((b) => paperOf[b]).sort((a, b) => a.year - b.year || a.label.localeCompare(b.label));
  }

  // best status of each species in each paper: Map(species -> Map(bibcode -> record))
  function bestByPaper(agg) {
    const out = new Map();
    for (const a of agg) {
      const m = new Map();
      for (const r of a.records) {
        const cur = m.get(r.bibcode);
        if (!cur || RANK[r.status] < RANK[cur.status]) m.set(r.bibcode, r);
      }
      out.set(a.key, m);
    }
    return out;
  }

  // per paper: species known before it, first detected in it, tentative only so far, and detected in it
  function growthSteps(agg, papers) {
    const best = bestByPaper(agg);
    const known = new Set();
    return papers.map((p) => {
      const det = [...best].filter(([, m]) => m.get(p.bibcode)?.status === "detected").map(([k]) => k);
      const tent = [...best].filter(([k, m]) => m.get(p.bibcode)?.status === "tentative" && !known.has(k)).map(([k]) => k);
      const before = known.size;
      const added = det.filter((k) => !known.has(k));
      added.forEach((k) => known.add(k));
      return { p, before, added, tent, n: det.length };
    });
  }
  const addsSpecies = (st) => st.added.length || st.tent.length;
  // `only`: rows only for the papers that add a species (detected or tentative); the totals still count every paper
  function growthSVG(agg, papers, only = false) {
    const all = growthSteps(agg, papers), steps = only ? all.filter(addsSpecies) : all;
    const last = all[all.length - 1], total = (last ? last.before + last.added.length : 0) || 1;
    const W = 1040, L = 210, BAR = 360, T = 6, rowH = 34, H = T + steps.length * rowH + 26;
    const x = (n) => L + (n / total) * BAR;
    const svgText = (html) => html.replace(/<sup>(.*?)<\/sup>/g, '<tspan baseline-shift="super" font-size="9">$1</tspan>')
      .replace(/<sub>(.*?)<\/sub>/g, '<tspan baseline-shift="sub" font-size="9">$1</tspan>').replace(/<i>(.*?)<\/i>/g, "$1");
    const names = (keys, max = 9) => keys.slice(0, max).map((k) => svgText(sp(k).html)).join(", ") + (keys.length > max ? `, +${keys.length - max} more` : "");
    let body = "";
    steps.forEach((s, i) => {
      const cy = T + i * rowH + rowH / 2;
      const tip = `<b>${esc(s.p.label)}</b><br>${plural(s.n, "species")} detected · ${s.added.length} first reported toward this star${s.tent.length ? `<br>tentative only: ${s.tent.map(esc).join(", ")}` : ""}`;
      body += `<g data-tip="${esc(tip)}">
        <rect class="row-band" x="0" y="${cy - rowH / 2}" width="${W}" height="${rowH}" rx="4"/>
        <text class="row-label" x="${L - 14}" y="${cy + 4}" text-anchor="end">${esc(s.p.label)}</text>
        ${s.before ? `<rect class="g-known" x="${L}" y="${cy - 8}" width="${x(s.before) - L}" height="16" rx="3"/>` : ""}
        ${s.added.length ? `<rect class="g-new" x="${x(s.before)}" y="${cy - 8}" width="${x(s.before + s.added.length) - x(s.before)}" height="16" rx="3"/>` : ""}
        <text class="g-total" x="${x(s.before + s.added.length) + 8}" y="${cy + 4}">${s.before + s.added.length}</text>
        <text class="g-added" x="${L + BAR + 44}" y="${cy + 4}">${s.added.length ? `+${s.added.length}: ${names(s.added)}` : s.tent.length ? `tentative: ${names(s.tent)}` : "no new species"}</text>
      </g>`;
    });
    const axis = `<line class="gridline" x1="${L}" x2="${L}" y1="${T}" y2="${H - 22}"/>`;
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Species detected toward this star, cumulative, paper by paper">${axis}${body}</svg>`;
  }

  function historyMatrix(agg, papers) {
    const best = bestByPaper(agg);
    const keys = new Set(agg.map((a) => a.key));
    const isoOf = new Map();
    for (const k of keys) {
      const m = sp(k);
      if (m.isotopologue && keys.has(m.parent)) isoOf.set(m.parent, [...(isoOf.get(m.parent) || []), k]);
    }
    const tops = [...keys].filter((k) => !(sp(k).isotopologue && keys.has(sp(k).parent)));
    const cell = (k, p, iso) => {
      const r = best.get(k).get(p.bibcode);
      if (!r) {
        // a parent row with its isotopologues folded: name the isotopologues this paper reports
        const only = iso ? [] : (isoOf.get(k) || []).filter((i) => best.get(i).has(p.bibcode));
        return only.length
          ? `<td class="mx iso-only" data-tip="${esc(`Only isotopologues in ${p.label}: ${only.join(", ")}`)}">${only.map((i) => `${glyph(best.get(i).get(p.bibcode).status)}<span class="small">${sp(i).html}</span>`).join(" ")}</td>`
          : `<td class="mx none"><span class="dash">·</span></td>`;
      }
      const maser = emissionOf(r) === "maser";
      const tip = `<b>${esc(sp(k).key)}</b> · ${esc(STATUS_SHORT[r.status])}${maser ? " (maser lines only)" : ""}<br>${esc(p.label)}<br><span class='muted'>${esc(r.facility || "")}</span>`;
      return `<td class="mx ${r.status}" data-tip="${esc(tip)}">${glyph(r.status)}${maser ? `<span class="mz">m</span>` : ""}</td>`;
    };
    const row = (k, iso) => `<tr${iso ? ` class="iso-row" data-iso-of="${esc(sp(k).parent)}" hidden` : ""}>
      <th scope="row" data-species="${esc(k)}" class="${iso ? "iso" : ""}">${sp(k).html}${!iso && isoOf.get(k) ? ` <button class="iso-toggle" data-parent="${esc(k)}" aria-expanded="false">+${isoOf.get(k).length}</button>` : ""}</th>
      ${papers.map((p) => cell(k, p, iso)).join("")}</tr>`;
    const body = FAMILIES.map((f) => {
      const fam = tops.filter((k) => sp(k).family === f).sort((a, b) => sp(a).parent.localeCompare(sp(b).parent) || a.localeCompare(b));
      if (!fam.length) return "";
      return `<tr class="fam-head"><th colspan="${papers.length + 1}"><span class="fam-swatch" style="background:${famVar(f)}"></span>${f}</th></tr>`
        + fam.map((k) => row(k, false) + (isoOf.get(k) || []).sort().map((i) => row(i, true)).join("")).join("");
    }).join("");
    return `<div class="table-wrap"><table class="matrix history">
      <thead><tr><th></th>${papers.map((p) => `<th><a href="#/papers?q=${encodeURIComponent(p.bibcode)}" title="${esc(p.title || "")}">${esc(p.label)}</a></th>`).join("")}</tr></thead>
      <tbody>${body}</tbody></table></div>`;
  }

  function historyHTML(agg) {
    const papers = historyPapers(agg);
    if (!papers.length) return `<div class="card pad"><div class="empty">No records yet.</div></div>`;
    if (papers.length < 2)
      return `<div class="card pad"><div class="empty">All records come from one paper (${esc(papers[0].label)}). The history becomes useful once more papers are curated.</div></div>`;
    // a long history opens on the papers that added species
    const long = papers.length > 20, milestones = growthSteps(agg, papers).filter(addsSpecies).length;
    return `<div class="card pad">
        <div class="toolbar" style="margin:0 0 4px"><h3 style="margin:0">Inventory growth</h3>${long ? `<div class="seg" role="group" aria-label="Papers shown" id="growth-seg"><button data-only="1" class="on" aria-pressed="true">Papers adding species (${milestones})</button><button data-only="0" aria-pressed="false">All ${papers.length} papers</button></div>` : ""}</div>
        <p class="small muted" style="margin:0 0 10px">Species detected toward this star after each paper, in order of publication: <span class="g-key known"></span> known before the paper, <span class="g-key new"></span> first reported in it.</p>
        <div class="chart" id="growth">${growthSVG(agg, papers, long)}</div>
      </div>
      <div class="card" style="margin-top:14px">
        <div class="pad" style="padding-bottom:0"><h3 style="margin:0 0 4px">Species by paper</h3>
        <p class="small muted" style="margin:0 0 10px">One column per paper, oldest first. Click a species for its records; <b>+N</b> shows its isotopologues. A dot means no record in that paper, not a non-detection.</p></div>
        <div id="timeline">${historyMatrix(agg, papers)}</div>
        <div class="legend pad legend-accent-detected" style="padding-top:8px"><span>${glyph("detected")}Detected</span><span>${glyph("tentative")}Tentative</span><span>${glyph("not_detected")}Upper limit / not detected</span><span><span class="dash">·</span>&nbsp;No record in the paper</span><span><span class="mz">m</span>&nbsp;Maser lines only</span></div>
      </div>`;
  }

  function recordsTable(recs, { showSpecies = true } = {}) {
    if (!recs.length) return `<div class="empty">No records match.</div>`;
    const rows = recs.map((r) => {
      const p = paperOf[r.bibcode];
      const q = r.quantities || [];
      const shown = q.slice(0, 2).map(qtyHTML).join("") + (q.length > 2 ? `<span class="qty muted small">+${q.length - 2} more</span>` : "") || `<span class="muted">—</span>`;
      const page = r.audit?.quote?.page ?? r.evidence.page;
      const pdf = p.pdf_url ? `${p.pdf_url}#page=${page}` : null;
      const detail = `
        <tr class="detail" hidden><td colspan="${showSpecies ? 6 : 5}">
          <div class="detail-grid">
            <div>
              <div class="eyebrow" style="margin:8px 0 6px">Evidence · ${esc(r.evidence.location || "")}, page ${esc(page)}</div>
              <blockquote class="quote">${esc(r.evidence.quote)}</blockquote>
              ${p.text_source === "scan_ocr" || p.text_source === "scan_ocr_local" ? `<div class="small amend">${esc(SCAN[p.text_source].tip)}</div>` : ""}
              ${p.outside_search ? `<div class="small amend">${esc(OUTSIDE_TIP)}</div>` : ""}
              ${r.evidence.amended ? `<div class="small amend">Quote amended during integration: ${esc(r.evidence.amended.reason)}<br><span class="muted">Extractor’s original: “${esc(r.evidence.original_quote)}”</span></div>` : ""}
              ${r.added ? `<div class="small amend">Record added during integration by ${esc(r.added.by)} (the extractor left it out): ${esc(r.added.reason)}</div>` : ""}
              ${Object.entries(r.amended_fields || {}).map(([f, a]) => `<div class="small amend">${{ species: "Species", status: "Status", emission: "Emission", transitions: "Transitions", facility: "Facility", observations: "Searches", first_detection_claim: "First-detection claim" }[f] || esc(f)} corrected during integration by ${esc(a.by)}: ${esc(a.reason)}<br><span class="muted">Extractor’s original: ${a.original === "" && f === "emission" ? "none (a record made before maser lines were flagged, read as thermal)" : esc([].concat(a.original).join("; "))}</span></div>`).join("")}
              ${(r.dropped_quantities || []).map((x) => `<div class="small amend">Value removed during integration by ${esc(x.dropped.by)}: ${esc(x.dropped.reason)}<br><span class="muted">Extractor’s value: ${esc(x.kind.replace(/_/g, " "))} ${esc(x.value)} ${esc(x.unit)}</span></div>`).join("")}
              <div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;font-size:13px">
                ${pdf ? `<a href="${esc(pdf)}" target="_blank" rel="noopener">Open page ${esc(page)} in the arXiv PDF ↗</a>` : ""}
                ${p.doi ? `<a href="https://doi.org/${esc(p.doi)}" target="_blank" rel="noopener">Published version (DOI) ↗</a>` : ""}
                <a href="https://ui.adsabs.harvard.edu/abs/${encodeURIComponent(p.bibcode)}" target="_blank" rel="noopener">ADS ↗</a>
              </div>
              ${r.audit?.quote?.claimed_page ? `<p class="small muted">Model cited page ${esc(r.audit.quote.claimed_page)}; the audit found the quote on page ${esc(page)}.</p>` : ""}
              ${q.length ? `<div class="eyebrow" style="margin:18px 0 6px">Values · each traced to its own quote</div>
                <div class="values">${q.map((x, i) => {
                  const v = r.audit?.values?.[i];
                  const ev = x.evidence || r.evidence;
                  const vp = v?.quote?.page ?? ev.page;
                  return `<div class="value-item">
                    <div class="value-head">${qtyHTML(x)}${valueBadge(v, p)}</div>
                    ${x.method ? `<div class="small muted">${esc(x.method)}</div>` : ""}
                    ${x.components ? `<div class="small muted">Across ${esc(x.components)}</div>` : ""}
                    <blockquote class="quote small-quote">${esc(ev.quote)}</blockquote>
                    ${x.added ? `<div class="small amend">Added during integration by ${esc(x.added.by)} (the extractor left it out): ${esc(x.added.reason)}</div>` : ""}
                    ${x.replaced ? `<div class="small amend">Value replaced during integration by ${esc(x.replaced.by)}: ${esc(x.replaced.reason)}<br><span class="muted">Extractor’s value: ${esc(x.replaced.original.value)} ${esc(x.replaced.original.unit)} (${esc(x.replaced.original.limit)})</span></div>` : ""}
                    ${ev.amended ? `<div class="small amend">Quote amended during integration by ${esc(ev.amended.by)}: ${esc(ev.amended.reason)}<br><span class="muted">Extractor’s original: “${esc(ev.original_quote)}”</span></div>` : ""}
                    <div class="small muted">${esc(ev.location || "")} · ${p.pdf_url ? `<a href="${esc(p.pdf_url)}#page=${esc(vp)}" target="_blank" rel="noopener">page ${esc(vp)} ↗</a>` : `page ${esc(vp)}`}</div>
                    ${x.evidence_max ? (() => {
                      const em = x.evidence_max, mp = v?.quote_max?.page ?? em.page;
                      return `<div class="eyebrow" style="margin:10px 0 4px">Maximum</div>
                        <blockquote class="quote small-quote">${esc(em.quote)}</blockquote>
                        ${em.amended ? `<div class="small amend">Quote amended during integration by ${esc(em.amended.by)}: ${esc(em.amended.reason)}<br><span class="muted">Extractor’s original: “${esc(em.original_quote)}”</span></div>` : ""}
                        <div class="small muted">${esc(em.location || "")} · ${p.pdf_url ? `<a href="${esc(p.pdf_url)}#page=${esc(mp)}" target="_blank" rel="noopener">page ${esc(mp)} ↗</a>` : `page ${esc(mp)}`}</div>`;
                    })() : ""}
                  </div>`;
                }).join("")}</div>` : ""}
            </div>
            <dl class="kv" style="margin-top:8px">
              <dt>As written</dt><dd>${esc(r.species_raw)}${r.variant ? ` (${esc(r.variant)})` : ""}</dd>
              <dt>Transitions</dt><dd>${esc((r.transitions || []).join("; ")) || "—"}</dd>
              <dt>Lines</dt><dd>${EMISSION[emissionOf(r)]}</dd>
              <dt>Region</dt><dd>${esc(r.region) || "—"}</dd>
              <dt>First detection?</dt><dd>${r.first_detection_claim ? "Claimed by the paper" : "No claim"}</dd>
              <dt>Extracted by</dt><dd>${esc(r.model)}</dd>
              <dt>Source hash</dt><dd class="hash">${esc((p.provenance?.source_sha256 || "").slice(0, 16))}…</dd>
              <dt>Prompt hash</dt><dd class="hash">${esc((p.provenance?.prompt_sha256 || "").slice(0, 16))}…</dd>
              <dt>Record</dt><dd class="hash">${esc(r.id)}</dd>
            </dl>
          </div>
        </td></tr>`;
      return `<tr class="rec" tabindex="0" aria-expanded="false">
        ${showSpecies ? `<td><a class="sp" href="#/molecule/${encodeURIComponent(r.species)}" onclick="event.stopPropagation()">${sp(r.species).html}</a>${r.variant ? ` <span class="muted small">${esc(r.variant)}</span>` : ""}</td>` : ""}
        <td><span class="status-cell">${glyph(r.status)}${esc(STATUS_SHORT[r.status])}</span>${maserTag(r)}${r.first_detection_claim ? ` <span class="pill pill-sm" title="The paper claims the first detection of this species in this star">1st</span>` : ""}</td>
        <td class="num">${shown}</td>
        <td>${esc(r.facility) || "—"}</td>
        <td style="white-space:nowrap"><a href="#/papers?q=${encodeURIComponent(p.bibcode)}" onclick="event.stopPropagation()">${esc(p.label)}</a></td>
        <td>${auditBadge(r)}</td>
      </tr>${detail}`;
    }).join("");
    return `<div class="table-wrap"><table>
      <thead><tr>${showSpecies ? "<th>Species</th>" : ""}<th>Status</th><th>Quantities</th><th>Facility</th><th>Paper</th><th>Audit</th></tr></thead>
      <tbody>${rows}</tbody></table></div>`;
  }

  function wireTable(root) {
    root.querySelectorAll("tr.rec").forEach((tr) => {
      const toggle = () => {
        const d = tr.nextElementSibling;
        d.hidden = !d.hidden;
        tr.classList.toggle("open", !d.hidden);
        tr.setAttribute("aria-expanded", String(!d.hidden));
      };
      tr.addEventListener("click", toggle);
      tr.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
    });
  }

  function wireTooltips(root) {
    root.querySelectorAll("[data-tip]").forEach((el) => {
      el.addEventListener("mouseenter", () => { tooltip.innerHTML = el.dataset.tip; tooltip.hidden = false; });
      el.addEventListener("mousemove", (e) => {
        const w = tooltip.offsetWidth;
        tooltip.style.left = `${Math.min(e.clientX + 14, innerWidth - w - 8)}px`;
        tooltip.style.top = `${e.clientY + 14}px`;
      });
      el.addEventListener("mouseleave", () => { tooltip.hidden = true; });
    });
  }

  // ---------- star classes ----------
  // A star with `class_statistics: false` (a caveat override, e.g. V838 Mon) is shown under its class but counted in
  // no class group or total.
  function inClassStats(s) { return s.class_statistics !== false; }
  // The star's class as text, with a warning mark when the papers leave its nature in doubt (the caveat in the tooltip).
  function typeHTML(s) {
    return esc(s.type) + (s.caveat ? ` <span class="caveat-mark" title="${esc(s.caveat)}" aria-label="${esc(s.caveat)}">${ICON.warn}</span>` : "");
  }
  function starClass(type) {
    const t = (type || "").toLowerCase();
    if (t.includes("b[e]")) return "bes";
    if (t.includes("yellow") || t.includes("post-red")) return "yhg";
    if (t.includes("red supergiant")) return "rsg";
    if (t.includes("lbv")) return t.includes("candidate") ? "lbvc" : "lbv";
    return "other";
  }
  const CLASS_INFO = {
    lbv: { label: "Luminous blue variable", blurb: "Hot, unstable and extremely luminous. LBVs show S Dor variability and occasional giant eruptions that eject massive, often bipolar nebulae." },
    lbvc: { label: "LBV candidate", blurb: "LBV-like star and nebula whose S Dor variability has not been confirmed. Its ring nebula records past episodes of heavy mass loss." },
    yhg: { label: "Yellow hypergiant", blurb: "Cool, extremely luminous post–red-supergiant stars close to the Yellow Void, prone to outbursts and wrapped in detached molecular shells." },
    bes: { label: "B[e] supergiant", blurb: "Hot supergiants with forbidden-line emission and a dense, dusty circumstellar disk or ring, frequently in binary systems." },
    rsg: { label: "Red supergiant", blurb: "Cool, extended supergiants driving slow, dusty winds." },
    other: { label: "Evolved star", blurb: "" },
    // classes without a region of their own on the schematic HR diagram
    wr: { label: "Wolf-Rayet star", blurb: "Hot, helium-burning stars that have shed most of their hydrogen envelope; their dense, fast winds show broad emission lines of helium, nitrogen or carbon, and some sit inside ring nebulae of earlier ejecta." },
    bsg: { label: "Blue supergiant", blurb: "Hot, luminous OBA supergiants, either before or after a red-supergiant phase." },
    ysg: { label: "Yellow supergiant", blurb: "Luminous F–G supergiants crossing between the blue and red supergiant phases; the most luminous of them are the yellow hypergiants." },
  };
  // the class text of a star page: CLASS_INFO by starClass, with the classes starClass folds into others
  function classInfo(type) {
    const t = (type || "").toLowerCase();
    if (t.includes("wolf-rayet")) return CLASS_INFO.wr;
    if (t.includes("blue supergiant")) return CLASS_INFO.bsg;
    if (t.includes("yellow supergiant")) return CLASS_INFO.ysg;
    return CLASS_INFO[starClass(type)];
  }
  // Star colour from T_eff (first value in the fact sheet), else from the class.
  const CLASS_TEFF = { lbv: 20000, lbvc: 20000, bes: 18000, yhg: 7000, rsg: 3600, other: 10000 };
  function starTeff(s) {
    const t = (s.params || []).find((p) => p.param === "teff" && typeof p.numeric === "number");
    return t ? t.numeric : CLASS_TEFF[starClass(s.type)];
  }
  function tempColor(T) {
    // saturated, display-friendly stops (not a true blackbody), hot → cool
    const stops = [[30000, [74, 124, 255]], [18000, [110, 156, 255]], [10000, [178, 204, 255]],
                   [8000, [255, 236, 170]], [6500, [255, 206, 84]], [5000, [255, 164, 64]], [3500, [240, 96, 60]]];
    if (T >= stops[0][0]) return `rgb(${stops[0][1]})`;
    for (let k = 1; k < stops.length; k++) {
      const [t1, c1] = stops[k - 1], [t2, c2] = stops[k];
      if (T >= t2) {
        const f = (T - t2) / (t1 - t2);
        return `rgb(${c2.map((c, n) => Math.round(c + f * (c1[n] - c)))})`;
      }
    }
    return `rgb(${stops[stops.length - 1][1]})`;
  }
  // Icon colour: the first T_eff a paper reports, else the characteristic temperature of the star's class,
  // else neutral (the generic "Evolved massive star" has no characteristic temperature).
  const reportedTeff = (s) => (s.params || []).find((p) => p.param === "teff" && typeof p.numeric === "number");
  const classTeff = (type) => {
    const cls = starClass(type);
    if (cls !== "other") return CLASS_TEFF[cls];
    if (/blue supergiant/i.test(type || "")) return 20000;
    if (/wolf-rayet/i.test(type || "")) return 50000;
    return null;
  };
  const starColor = (s) => {
    const t = reportedTeff(s)?.numeric ?? classTeff(s.type);
    return t ? tempColor(t) : "var(--star-none)";
  };
  function starIcon(s, size = 64) {
    const t = reportedTeff(s), ct = classTeff(s.type), c = starColor(s);
    const title = t ? `Colour from T_eff ${Math.round(t.numeric)} K (${paperOf[t.bibcode]?.label || t.bibcode})`
      : ct ? `No T_eff reported: colour of a typical ${s.type.toLowerCase()} (~${ct} K)` : "No T_eff reported and no class temperature: neutral colour";
    // flat: a solid disc and a faint halo, no gradients
    return `<svg class="star-icon" viewBox="0 0 64 64" width="${size}" height="${size}" aria-hidden="true"><title>${esc(title)}</title>
      <circle cx="32" cy="32" r="24" style="fill:${c};fill-opacity:.16"/>
      <circle cx="32" cy="32" r="15" style="fill:${c};stroke:color-mix(in srgb, ${c} 75%, var(--ink));stroke-opacity:.25;stroke-width:1"/>
    </svg>`;
  }

  // ---------- stellar parameters ----------
  const PARAM = {
    spectral_type: { label: "Spectral type", kind: "text" },
    teff: { label: "T<sub>eff</sub>", unit: "K", fmt: (n) => Math.round(n).toLocaleString("en-US").replace(/,/g, " ") },
    luminosity: { label: "Luminosity", unit: "log L/L<sub>☉</sub>", fmt: (n) => n.toFixed(2) },
    radius: { label: "Radius", kind: "text" },
    current_mass: { label: "Current mass", unit: "M<sub>☉</sub>", fmt: (n) => sig(n) },
    initial_mass: { label: "Initial mass", unit: "M<sub>☉</sub>", fmt: (n) => sig(n) },
    age: { label: "Age", kind: "text" },
    distance: { label: "Distance", unit: "kpc", fmt: (n) => sig(n) },
    systemic_velocity: { label: "Systemic velocity", unit: "km s<sup>−1</sup>", fmt: (n) => sig(n) },
    mass_loss_rate: { label: "Mass-loss rate", unit: "M<sub>☉</sub> yr<sup>−1</sup>", fmt: (n) => sciHTML(n) },
    expansion_velocity: { label: "Expansion velocity", unit: "km s<sup>−1</sup>", fmt: (n) => sig(n) },
    shell_mass: { label: "Shell / ejecta mass", unit: "M<sub>☉</sub>", fmt: (n) => sig(n) },
    shell_size: { label: "Shell size", kind: "text" },
    binarity: { label: "Multiplicity", kind: "text" },
  };
  const PARAM_GROUPS = [
    ["The star", ["spectral_type", "teff", "luminosity", "radius", "current_mass", "initial_mass", "age"]],
    ["Distance & motion", ["distance", "systemic_velocity"]],
    ["Mass loss", ["mass_loss_rate", "expansion_velocity"]],
    ["Circumstellar material", ["shell_mass", "shell_size"]],
    ["Multiplicity", ["binarity"]],
  ];
  function sig(n) { return n >= 100 ? String(Math.round(n)) : String(+n.toPrecision(2)); }
  function sciHTML(n) {
    if (!n) return "0";
    const e = Math.floor(Math.log10(Math.abs(n)));
    const m = +(n / 10 ** e).toPrecision(2);
    return `${m === 1 ? "" : `${m} × `}10<sup>${String(e).replace("-", "−")}</sup>`;
  }
  // stellar parameters are cited, not quoted: the audit only checks that the number appears in the paper
  // (prototype entries carried a quote, checked as before)
  const paramOk = (p) => p.audit && (p.evidence ? ["exact", "exact_moved"].includes(p.audit.quote?.verdict) && p.audit.in_quote : p.audit.in_paper !== false);
  const firstNum = (s, key) => (s.params || []).find((p) => p.param === key && typeof p.numeric === "number");

  const FACT_MAIN = ["spectral_type", "teff", "luminosity", "distance", "current_mass", "initial_mass", "mass_loss_rate", "expansion_velocity", "shell_mass", "binarity"];
  const FACT_MORE = ["radius", "age", "systemic_velocity", "shell_size"];

  // Multiplicity: the state each paper claims, as a glyph; the paper's own words stay in the panel.
  const MULT = {
    multiple: { label: "Multiple system", circles: ["full", "full", "full"] },
    binary: { label: "Binary", circles: ["full", "full"] },
    suspected: { label: "Companion suspected", circles: ["full", "open"] },
    none_found: { label: "No companion found", circles: ["full", "dashed"] },
  };
  const MULT_RANK = ["multiple", "binary", "suspected", "none_found"];  // strongest claim first
  function multGlyph(state) {
    const m = MULT[state];
    if (!m) return "";
    const r = 4.5, step = 12, w = step * (m.circles.length - 1) + 2 * r + 2;
    return `<svg class="mult-glyph mult-${state}" viewBox="0 0 ${w} 11" width="${w}" height="11" aria-hidden="true">${m.circles.map((c, i) =>
      `<circle class="${c}" cx="${r + 1 + i * step}" cy="5.5" r="${r}"/>`).join("")}</svg>`;
  }
  const multRank = (p) => { const i = MULT_RANK.indexOf(p.multiplicity); return i < 0 ? MULT_RANK.length : i; };
  const MULT_LEGEND = `<p class="mult-legend small muted">${MULT_RANK.map((k) => `<span>${multGlyph(k)} ${MULT[k].label.toLowerCase()}</span>`).join("")}<span>Each line is what that paper states; the tile shows the strongest claim.</span></p>`;

  function factValue(key, e) {
    const def = PARAM[key];
    if (key === "binarity") return esc(e.value);
    if (def.kind === "text" || typeof e.numeric !== "number") return `${esc(e.value)}${def.kind === "text" && key !== "spectral_type" ? ` <span class="u">${unit(e.unit)}</span>` : ""}`;
    const lim = { upper: "&lt; ", lower: "&gt; ", approx: "≈ " }[e.limit] || "";
    return `${lim}${def.fmt(e.numeric)} <span class="u">${def.unit}</span>`;
  }

  function tileValue(key, first) {
    if (key !== "binarity") return `<span class="f-value">${factValue(key, first)}</span>`;
    const m = MULT[first.multiplicity];
    if (!m) return `<span class="f-value f-text">${esc(first.value)}</span>`;
    return `<span class="f-value f-mult">${multGlyph(first.multiplicity)}<span>${m.label}</span>${first.key_number ? `<span class="u">${esc(first.key_number)}</span>` : ""}</span>`;
  }

  // A fact is a tile; its sources open in one panel under the tile's row (one at a time).
  function factHTML(key, entries) {
    const def = PARAM[key];
    const ordered = key === "binarity" ? [...entries].sort((a, b) => multRank(a) - multRank(b)) : entries;
    const first = key === "binarity" ? ordered[0] : entries.find((p) => typeof p.numeric === "number") || entries[0];
    const others = entries.length - 1;
    const warn = entries.some((p) => !paramOk(p));
    const differ = key === "binarity" && new Set(entries.map((p) => p.multiplicity)).size > 1;
    const body = ordered.map((p) => {
      const paper = paperOf[p.bibcode];
      const ads = `https://ui.adsabs.harvard.edu/abs/${encodeURIComponent(p.bibcode)}`;
      const origin = p.origin === "adopted" ? `adopted${p.cited ? ` from ${esc(p.cited)}` : ""}` : p.origin === "this_paper" ? "derived in this paper" : "";
      const value = key === "binarity" ? `<span class="f-entry-mult">${multGlyph(p.multiplicity)}${factValue(key, p)}</span>` : `<b>${factValue(key, p)}</b>`;
      return `<div class="f-entry">
          <div>${value} <span class="muted small">· <a href="${ads}" target="_blank" rel="noopener">${esc(paper?.label || p.bibcode)} ↗</a>${origin ? ` · ${origin}` : ""}${paramOk(p) ? "" : ` · <span class="badge warn">${ICON.warn}number not found in paper</span>`}</span></div>
          ${p.note ? `<div class="small muted">${esc(p.note)}</div>` : ""}
          ${Object.entries(p.amended_fields || {}).map(([f, a]) => `<div class="small amend">${esc(f)} corrected during integration by ${esc(a.by)}: ${esc(a.reason)}<br><span class="muted">Extractor’s original: ${esc(a.original === null ? "none" : String(a.original))}</span></div>`).join("")}
          ${p.evidence ? `<blockquote class="quote small-quote">${esc(p.evidence.quote)}</blockquote>` : ""}
        </div>`;
    }).join("");
    const n = entries.length;
    return `<button type="button" class="fact2${key === "binarity" ? " wide" : ""}" data-fact="${key}" aria-expanded="false">
        <span class="f-label">${def.label}<span class="f-chev" aria-hidden="true"></span></span>
        ${tileValue(key, first)}
        <span class="f-src">${esc(paperOf[first.bibcode]?.label || first.bibcode)}${others ? ` · +${others}` : ""}${differ ? " · papers differ" : ""}${warn ? " · check" : ""}</span>
      </button>
      <template data-fact-body="${key}">
        <div class="f-panel-head"><span><b>${def.label}</b> <span class="muted">· ${n} source${n === 1 ? "" : "s"}</span></span>
          <button type="button" class="f-close" aria-label="Close ${def.label} sources">Close <kbd>Esc</kbd></button></div>
        ${key === "binarity" ? MULT_LEGEND : ""}
        <div class="f-body">${body}</div>
      </template>`;
  }

  function factSheetHTML(s) {
    const params = s.params || [];
    if (!params.length) return `<div class="empty">No stellar parameters extracted yet.</div>`;
    const build = (keys) => keys.map((k) => [k, params.filter((p) => p.param === k)]).filter(([, e]) => e.length).map(([k, e]) => factHTML(k, e)).join("");
    const more = build(FACT_MORE);
    // values removed during integration (amend.py --drop-parameter): not in the fact sheet, listed with the reason
    const dropped = (s.dropped_params || []).map((p) => `<div class="small amend">Value removed during integration by ${esc(p.dropped.by)}: ${esc(p.dropped.reason)}<br><span class="muted">Extractor’s value: ${esc((PARAM[p.param]?.label || p.param).toLowerCase())} ${esc(p.value)} ${esc(p.unit)} (${esc(paperOf[p.bibcode]?.label || p.bibcode)})</span></div>`).join("");
    return `<div class="facts card">${build(FACT_MAIN)}</div>
      ${more ? `<details class="facts-more"><summary>Show all parameters</summary><div class="facts card">${more}</div></details>` : ""}${dropped}`;
  }

  // Open a fact's sources under its row; the same tile, Close, Esc or a click elsewhere closes it.
  function closeFacts() {
    document.querySelectorAll(".f-panel").forEach((el) => el.remove());
    document.querySelectorAll(".fact2[aria-expanded=true]").forEach((t) => t.setAttribute("aria-expanded", "false"));
  }
  function openFact(tile) {
    const wasOpen = tile.getAttribute("aria-expanded") === "true";
    closeFacts();
    if (wasOpen) return;
    const grid = tile.parentElement;
    const tiles = [...grid.querySelectorAll(":scope > .fact2")];
    const rowEnd = tiles.filter((t) => t.offsetTop === tile.offsetTop).pop();
    const panel = document.createElement("div");
    panel.className = "f-panel";
    panel.setAttribute("role", "region");
    panel.append(grid.querySelector(`template[data-fact-body="${tile.dataset.fact}"]`).content.cloneNode(true));
    panel.querySelector(".f-close").addEventListener("click", () => { closeFacts(); tile.focus(); });
    (rowEnd.nextElementSibling?.tagName === "TEMPLATE" ? rowEnd.nextElementSibling : rowEnd).after(panel);
    tile.setAttribute("aria-expanded", "true");
  }
  function wireFacts(root) {
    root.querySelectorAll(".fact2").forEach((t) => t.addEventListener("click", () => openFact(t)));
  }
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || !document.querySelector(".f-panel")) return;
    const tile = document.querySelector(".fact2[aria-expanded=true]");
    closeFacts();
    tile?.focus();
  });
  document.addEventListener("click", (e) => {
    if (document.querySelector(".f-panel") && !e.target.closest(".f-panel, .fact2")) closeFacts();
  });

  // Schematic HR diagram with the curated stars; the current one highlighted and named, the others as context
  // (named in their tooltips). Positions as on the Visualizations page: chemistry.hrParameters (one cited value per
  // parameter, from the same paper where one gives both; limits not plotted).
  function hrdSVG(current) {
    const W = 420, H = 300, L = 40, R = 10, T = 10, B = 34;
    const TLO = 3.30, THI = 4.85, LLO = 3.6, LHI = 7.2;  // log T_eff 2000–70 000 K, log L/L☉ 3.6–7.2
    const x = (lt) => L + ((THI - lt) / (THI - TLO)) * (W - L - R);
    const y = (ll) => T + ((LHI - ll) / (LHI - LLO)) * (H - T - B);
    const pts = (arr) => arr.map(([a, b]) => `${x(a).toFixed(1)},${y(b).toFixed(1)}`).join(" ");
    const pos = (s) => { const h = chemistry.hrParameters(s); return h && { t: Math.log10(h.te.numeric), l: h.lu.numeric, h }; };
    const cls = starClass(current.type);
    const hl = (c) => (c === cls || (c === "lbv" && cls === "lbvc") ? " hl" : "");
    const xt = [[50000, "50k"], [30000, "30k"], [20000, "20k"], [10000, "10k"], [6000, "6k"], [4000, "4k"], [3000, "3k"]].map(([v, lab]) => [Math.log10(v), lab]);
    const yt = [4, 5, 6, 7];
    let g = `<defs><clipPath id="hrd-clip"><rect x="${L}" y="${T}" width="${W - L - R}" height="${H - T - B}"/></clipPath></defs>`;
    g += xt.map(([v]) => `<line class="gridline" x1="${x(v)}" x2="${x(v)}" y1="${T}" y2="${H - B}"/>`).join("");
    g += [4, 4.5, 5, 5.5, 6, 6.5, 7].map((v) => `<line class="gridline" x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}"/>`).join("");
    let plot = "";
    // schematic regions
    plot += `<polygon class="region${hl("lbv")}" points="${pts([[4.18, 5.25], [4.30, 5.25], [4.64, 6.62], [4.52, 6.62]])}"/>`;
    plot += `<text class="region-label${hl("lbv")}" transform="translate(${x(4.47)},${y(6.2)}) rotate(-56)">S Dor strip</text>`;
    plot += `<rect class="region void${hl("yhg")}" x="${x(4.0)}" y="${y(7.2)}" width="${x(3.86) - x(4.0)}" height="${y(5.6) - y(7.2)}"/>`;
    plot += `<text class="region-label${hl("yhg")}" x="${x(3.93)}" y="${y(5.6) + 12}" text-anchor="middle">Yellow Void</text>`;
    plot += `<rect class="region${hl("rsg")}" x="${x(3.64)}" y="${y(5.75)}" width="${x(3.5) - x(3.64)}" height="${y(4.5) - y(5.75)}" rx="6"/>`;
    plot += `<text class="region-label${hl("rsg")}" x="${x(3.57)}" y="${y(4.5) + 12}" text-anchor="middle">RSGs</text>`;
    plot += `<polyline class="hd-limit" points="${pts([[4.85, 6.85], [4.05, 5.8], [3.30, 5.8]])}"/>`;
    plot += `<text class="region-label" transform="translate(${x(4.8)},${y(6.78) - 6}) rotate(${(Math.atan2(y(5.8) - y(6.85), x(4.05) - x(4.85)) * 180 / Math.PI).toFixed(1)})">H–D limit</text>`;
    // the other stars: context only
    for (const s of A.stars.filter((o) => o.status === "curated" && o.id !== current.id)) {
      const p = pos(s);
      if (!p) continue;
      const cx = x(p.t), cy = y(p.l);
      plot += `<a href="#/star/${s.id}" data-tip="${esc(`<b>${esc(s.name)}</b><br>${esc(s.type)}`)}"><circle class="hr-other" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="3" style="fill:${tempColor(starTeff(s))}"/><circle class="hit" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="7"/></a>`;
    }
    const me = pos(current);
    let label = "";
    if (me) {
      // one position, no spread: the papers' other values can be of a companion, another optical depth or another
      // epoch, so they stay in the fact sheet with their notes
      const cx = x(me.t), cy = y(me.l);
      plot += `<circle class="hr-me-ring" cx="${cx}" cy="${cy}" r="10"/><circle class="hr-me" cx="${cx}" cy="${cy}" r="6.5" style="fill:${tempColor(me.h.te.numeric)}"/>`;
      // the name inside the plot: above the star unless near the top, on the side with room
      const w = 7.2 * current.name.length, inX = Math.min(Math.max(cx, L + w / 2 + 2), W - R - w / 2 - 2);
      const ly = cy - 15 < T + 12 ? cy + 24 : cy - 15;
      label = `<text class="hr-me-label" x="${inX.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="middle">${esc(current.name)}</text>`;
    }
    g += `<g clip-path="url(#hrd-clip)">${plot}</g>${label}`;
    g += xt.map(([v, lab]) => `<text class="axis-label" x="${x(v)}" y="${H - B + 16}" text-anchor="middle">${lab}</text>`).join("");
    g += yt.map((v) => `<text class="axis-label" x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`).join("");
    g += `<text class="axis-title" x="${(L + W - R) / 2}" y="${H - 3}" text-anchor="middle">T<tspan baseline-shift="sub" font-size="8">eff</tspan> (K)</text>`;
    g += `<text class="axis-title" transform="translate(11,${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">log L/L☉</text>`;
    return { svg: `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Schematic HR diagram">${g}</svg>`, placed: !!me, source: me?.h };
  }

  // ---------- inventory ----------
  function inventoryCardsHTML(agg) {
    const parents = new Map();
    for (const a of agg) {
      const m = sp(a.key);
      const e = parents.get(m.parent) || { parent: m.parent, family: m.family, main: null, isos: [] };
      if (a.key === m.parent) e.main = a; else e.isos.push(a);
      parents.set(m.parent, e);
    }
    const best = (e) => Math.min(...[e.main, ...e.isos].filter(Boolean).map((a) => RANK[a.status]));
    const papers = (e) => new Set([e.main, ...e.isos].filter(Boolean).flatMap((a) => [...a.papers])).size;
    const counts = FAMILIES.map((f) => [f, [...parents.values()].filter((e) => e.family === f && best(e) === 0).length]);
    const total = counts.reduce((t, [, n]) => t + n, 0) || 1;
    const fingerprint = `<div class="fingerprint">
      <div class="small muted" style="margin-bottom:6px">Parent species detected, by family: <b>${total === 1 && !counts.some(([, n]) => n) ? 0 : total}</b> (isotopologues counted with their parent)</div>
      <div class="fp-bar">${counts.filter(([, n]) => n).map(([f, n]) => `<span style="flex:${n};background:${famVar(f)}" title="${f}: ${n}"></span>`).join("")}</div>
      <div class="fp-legend">${counts.filter(([, n]) => n).map(([f, n]) => `<span><span class="fam-swatch" style="background:${famVar(f)}"></span>${f} <b>${n}</b><span class="muted"> · ${Math.round((100 * n) / total)}%</span></span>`).join("")}</div>
    </div>`;
    const groups = FAMILIES.map((f) => {
      const list = [...parents.values()].filter((e) => e.family === f).sort((a, b) => best(a) - best(b) || papers(b) - papers(a) || a.parent.localeCompare(b.parent));
      if (!list.length) return "";
      return `<div class="mol-family">
        <div class="mol-family-head"><span class="fam-swatch" style="background:${famVar(f)}"></span>${f}<span class="muted">${list.length} parent species</span></div>
        <div class="mol-cards">${list.map((e) => {
          const st = ["detected", "tentative", "not_detected"][best(e)];
          const pm = A.species[e.parent];
          const mainKey = e.main ? e.main.key : (e.isos[0] && e.isos[0].key);
          return `<div class="mol-tile ${st}" style="--fam:${famVar(f)}">
            <button class="mol-main chip-like" data-species="${esc(mainKey)}" aria-pressed="false">
              <span class="mol-formula">${pm ? pm.html : esc(e.parent)}</span>
              <span class="mol-name">${esc(pm?.name || NAMES_FALLBACK(e.parent))}</span>
              <span class="mol-meta">${glyph(st)}${STATUS_SHORT[st]} · ${plural(papers(e), "paper")}${e.main ? "" : ' · <span class="muted">isotopologues only</span>'}</span>
              ${firstClaimHTML(e.main ? e.main.records : [])}
            </button>
            ${e.isos.length ? `<div class="mol-isos">${e.isos.map((i) => `<button class="iso chip-like ${i.status}" data-species="${esc(i.key)}" aria-pressed="false" title="${esc(STATUS_SHORT[i.status])} · ${plural(i.papers.size, "paper")}">${glyph(i.status)}<span>${sp(i.key).html}</span></button>`).join("")}</div>` : ""}
          </div>`;
        }).join("")}</div>
      </div>`;
    }).join("");
    return fingerprint + groups;
  }
  const NAMES_FALLBACK = (p) => "";

  // Values stay with their paper: methods and assumptions differ between papers, so
  // they are listed, never put on a shared axis. Line kinds only for limits.
  const HEADLINE = new Set(["column_density", "abundance", "excitation_temperature", "rotational_temperature", "kinetic_temperature", "mass", "other"]);
  const shownValue = (r, q) => HEADLINE.has(q.kind) || ((q.limit === "upper" || q.limit === "lower") && r.status !== "detected");
  function reportedValuesHTML(recs) {
    const byPaper = new Map();
    for (const r of recs) {
      const qs = (r.quantities || []).filter((q) => shownValue(r, q));
      if (!qs.length) continue;
      const e = byPaper.get(r.bibcode) || [];
      e.push({ r, qs });
      byPaper.set(r.bibcode, e);
    }
    if (!byPaper.size) return `<div class="empty">No values reported for this star in the curated papers.</div>`;
    return [...byPaper.entries()].sort((a, b) => paperOf[a[0]].year - paperOf[b[0]].year).map(([bib, rows]) => {
      const p = paperOf[bib];
      const methods = [...new Set(rows.flatMap(({ qs }) => qs.map((q) => q.method).filter(Boolean)))];
      return `<details class="paper-vals">
        <summary><span><b>${esc(p.label)}</b> <span class="muted small">${rows.length} species</span></span>
          <span class="small muted pv-methods">${methods.length ? esc(methods.slice(0, 3).join(" · ")) + (methods.length > 3 ? ` · +${methods.length - 3}` : "") : "Method not stated"}</span></summary>
        <div class="table-wrap"><table><tbody>${rows.sort((a, b) => a.r.species.localeCompare(b.r.species)).map(({ r, qs }) => `<tr>
          <td style="white-space:nowrap"><a class="sp" href="#/molecule/${encodeURIComponent(r.species)}">${sp(r.species).html}</a></td>
          <td>${qs.map((q) => `${qtyHTML(q)}${q.components ? `<span class="small muted"> across ${esc(q.components)}</span>` : ""}`).join("")}</td>
          <td class="small muted">${esc([...new Set(qs.map((q) => q.method).filter(Boolean))].join("; ")) || "—"}</td></tr>`).join("")}</tbody></table></div>
      </details>`;
    }).join("");
  }

  // Every search recorded for a star: [{o, p, i}] with the paper and its index.
  function searchesOf(starId) {
    const out = [];
    for (const p of A.papers) (p.by_star?.[starId]?.observations || []).forEach((o, i) => out.push({ o, p, i }));
    return out;
  }
  function coverageHTML(starId) {
    const done = A.papers.filter((p) => p.by_star?.[starId]?.status === "done");
    const withCov = done.filter((p) => p.by_star[starId].has_coverage).length;
    const rows = searchesOf(starId);
    const note = `<p class="small muted" style="margin:8px 0 0">${withCov} of ${plural(done.length, "extracted paper")} record their searches. Papers extracted before 2026-09-30 do not; they gain coverage when re-extracted. A species missing from the inventory was either not covered or not detected at these sensitivities.</p>`;
    if (!rows.length) return `<div class="card"><div class="empty">No search coverage recorded yet for this star.</div></div>${note}`;
    return `<div class="card"><div class="table-wrap"><table>
      <thead><tr><th>Paper</th><th>Facility</th><th>Coverage</th><th>Sensitivity</th><th>Beam</th><th>Audit</th></tr></thead>
      <tbody>${rows.sort((a, b) => a.p.year - b.p.year).map(({ o, p }) => `<tr>
        <td style="white-space:nowrap">${esc(p.label)}</td><td>${esc(o.facility) || "—"}${o.added ? `<div class="small amend" title="${esc(o.added.reason)}">Added during integration by ${esc(o.added.by)} (the extractor left it out)</div>` : ""}${Object.entries(o.amended_fields || {}).map(([f, a]) => `<div class="small amend" title="${esc(a.reason)}">${esc(f.replace(/_/g, " "))} corrected during integration; extractor’s original: ${esc(a.original) || "empty"}</div>`).join("")}</td>
        <td>${esc(o.spectral_coverage) || "—"}</td><td>${esc(o.sensitivity) || "—"}</td><td>${esc(o.beam) || "—"}</td>
        <td title="${esc(`${o.evidence?.location || ""}, p. ${o.evidence?.page}: “${o.evidence?.quote || ""}”`)}">${o.audit ? (quoteOk(o.audit) ? verified(p) : `<span class="badge warn">${ICON.warn}Check quote</span>`) : `<span class="badge neutral">Not audited</span>`}</td></tr>`).join("")}</tbody></table></div></div>${note}`;
  }

  function ratiosHTML(recs) {
    const items = [];
    for (const r of recs) for (const q of r.quantities || []) {
      if (q.kind === "isotopic_ratio" || q.kind === "abundance_ratio") items.push({ r, q });
    }
    if (!items.length) return "";
    const iso = items.filter((i) => i.q.kind === "isotopic_ratio"), other = items.filter((i) => i.q.kind === "abundance_ratio");
    const card = ({ r, q }) => {
      const paper = paperOf[r.bibcode];
      const lim = { upper: "&lt; ", lower: "&gt; " }[q.limit] || (q.limit === "approx" ? "≈ " : "");
      return `<div class="ratio">
        <div class="ratio-v">${lim}${sci(q.value)}${q.error ? `<span class="muted"> ± ${errHTML(q.error)}</span>` : ""}</div>
        <div class="ratio-what">${esc(q.unit || "")}</div>
        <div class="ratio-src small muted">${sp(r.species).html} · ${esc(paper.label)}${q.method ? ` · ${esc(q.method)}` : ""}</div>
      </div>`;
    };
    return `<section>
      <h2>Diagnostic ratios</h2>
      <p class="small muted" style="margin:-6px 0 12px">Isotopic ratios such as <sup>12</sup>C/<sup>13</sup>C trace nucleosynthesis and mixing; abundance ratios trace chemistry. A ratio measured within one paper cancels most of the assumptions (beam, distance, H<sub>2</sub>) that make other values incomparable, but methods such as optical-depth corrections still differ between papers. As reported, each with its own quote in the records below.</p>
      ${iso.length ? `<div class="eyebrow" style="margin-bottom:8px">Isotopic ratios</div><div class="ratios">${iso.map(card).join("")}</div>` : ""}
      ${other.length ? `<div class="eyebrow" style="margin:16px 0 8px">Abundance ratios</div><div class="ratios">${other.map(card).join("")}</div>` : ""}
    </section>`;
  }

  function viewStar(id) {
    const s = byId[id];
    if (!s || s.status !== "curated") {
      app.innerHTML = `<div class="crumbs"><a href="#/">Atlas</a> / <a href="#/stars">Stars</a></div>
        <h1>${esc(s ? s.name : id)}</h1><p class="lede" style="margin-top:12px">${s ? "This star is in the curation queue and has no records yet." : "Unknown star."}</p>`;
      return;
    }
    const recs = A.records.filter((r) => r.star === id);
    const agg = aggregate(recs);
    const n = (st) => agg.filter((a) => a.status === st).length;
    const firstClaims = new Set(recs.filter((r) => r.first_detection_claim).map((r) => r.species)).size;
    const papersWith = new Set(recs.map((r) => r.bibcode)).size;
    const verified = recs.filter((r) => auditLevel(r) === "ok").length;
    const state = { species: route.params?.get("species") || null, status: "all" };
    const extractors = [...new Set(recs.map((r) => r.model))];
    const info = classInfo(s.type);
    const hrd = hrdSVG(s);
    const aliases = (s.aliases || []).filter((a) => a !== s.name && a !== s.ascii).slice(0, 4);
    const spt = (s.params || []).find((p) => p.param === "spectral_type");
    const dist = firstNum(s, "distance");

    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / <a href="#/stars">Stars</a> / ${esc(s.name)}</div>
      <div class="star-hero card">
        <div class="star-hero-main">
          <div class="class-row">${starIcon(s, 64)}
            <div><div class="eyebrow">${esc(s.type || info.label)}</div>
              <h1 style="margin-top:2px">${esc(s.name)}</h1>
              ${aliases.length ? `<div class="aliases">${aliases.map(esc).join(" · ")}</div>` : ""}
            </div>
          </div>
          <p class="lede" style="margin:16px 0 14px">${esc(s.summary)}</p>
          <div class="star-meta">${spt ? `<span><b>${esc(spt.value)}</b></span>` : ""}<span>RA <b>${esc(s.ra)}</b></span><span>Dec <b>${esc(s.dec)}</b></span></div>
          ${classSourceHTML(s)}
          ${s.caveat ? `<p class="small amend caveat">${ICON.warn} ${esc(s.caveat)}</p>` : ""}
          <div class="small" style="margin-top:12px;display:flex;gap:14px;flex-wrap:wrap">
            <a href="${esc(s.simbad)}" target="_blank" rel="noopener">SIMBAD ↗</a>
            <a href="#/compare?stars=${encodeURIComponent(s.id)}">Compare with other stars →</a>
          </div>
          ${info.blurb ? `<p class="small muted class-blurb">${esc(info.blurb)}</p>` : ""}
        </div>
        <div class="star-hero-side">
          <div class="chart hrd">${hrd.svg}</div>
          <p class="small muted" style="margin:6px 4px 0">Schematic regions after Humphreys &amp; Davidson (1994), Wolf (1989) and de Jager (1998). ${hrd.placed ? `Placed at T<sub>eff</sub> ${PARAM.teff.fmt(hrd.source.te.numeric)} K (${esc(paperOf[hrd.source.te.bibcode]?.label || hrd.source.te.bibcode)}) and log L/L<sub>☉</sub> ${hrd.source.lu.numeric.toFixed(2)} (${esc(paperOf[hrd.source.lu.bibcode]?.label || hrd.source.lu.bibcode)}); other values are in the fact sheet.` : "No T<sub>eff</sub> and L values (other than limits) in the curated papers yet, so the star is not placed."}</p>
        </div>
      </div>

      <section>
        <div class="toolbar"><h2 style="margin:0">Fact sheet</h2><span class="small muted">Click a value for its sources.</span></div>
        ${factSheetHTML(s)}
      </section>

      <section>
        <div class="tiles">
          <div class="tile card"><div class="v">${n("detected")}</div><div class="l">species detected</div></div>
          <div class="tile card"><div class="v">${n("tentative")}</div><div class="l">tentative only</div></div>
          <div class="tile card"><div class="v">${n("not_detected")}</div><div class="l">upper limits only</div></div>
          <div class="tile card"><div class="v">${firstClaims}</div><div class="l">claimed first detections</div></div>
          <div class="tile card"><div class="v">${papersWith}</div><div class="l">papers contributing</div></div>
          <div class="tile card"><div class="v">${verified}<span class="muted" style="font-size:16px"> / ${recs.length}</span></div><div class="l">records with verified quotes</div></div>
        </div>
      </section>

      <section>
        <div class="toolbar"><h2 style="margin:0">Molecular inventory</h2>
          <div class="legend"><span>${glyph("detected")}Detected</span><span>${glyph("tentative")}Tentative</span><span>${glyph("not_detected")}Upper limit</span></div>
        </div>
        <div class="card pad inventory2">${inventoryCardsHTML(agg)}</div>
        <p class="small muted" style="margin:8px 0 0">Species are grouped under their parent molecule, with isotopologues inside. Select any of them to filter the records below.</p>
      </section>

      <section>
        <h2>What was searched</h2>
        ${coverageHTML(id)}
      </section>

      <section>
        <div class="toolbar"><h2 style="margin:0">Reported values</h2><span class="small muted">Grouped by paper; click a paper to open it.</span></div>
        <div class="card">${reportedValuesHTML(recs)}</div>
        <p class="small muted" style="margin:8px 0 0">Values are listed as each paper reports them. They come from different methods (LTE, RADEX/LVG, analytical models) and assumptions (source size, H<sub>2</sub> reference, distance), so they are not compared across papers. Each value's quote is in the records below.</p>
      </section>

      ${ratiosHTML(recs)}

      <section>
        <h2>Detection history</h2>
        ${historyHTML(agg)}
      </section>

      <section>
        <div class="toolbar">
          <h2 style="margin:0">Records <span class="muted" id="rec-count" style="font-size:16px"></span></h2>
          <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
            <span class="filter-note" id="filter-note" hidden></span>
            <div class="seg" role="group" aria-label="Filter by status" id="status-seg">
              <button data-status="all" class="on">All</button><button data-status="detected">Detections</button><button data-status="tentative">Tentative</button><button data-status="not_detected">Upper limits</button>
            </div>
          </div>
        </div>
        <div class="card" id="records"></div>
      </section>
      <p class="small muted">Extracted by ${extractors.map(esc).join(", ") || "—"}.</p>`;

    const renderRecords = () => {
      const list = recs
        .filter((r) => (!state.species || r.species === state.species) && (state.status === "all" || r.status === state.status))
        .sort((a, b) => a.species.localeCompare(b.species) || a.year - b.year);
      const box = document.getElementById("records");
      box.innerHTML = recordsTable(list);
      wireTable(box);
      document.getElementById("rec-count").textContent = `· ${list.length}`;
      const note = document.getElementById("filter-note");
      note.hidden = !state.species;
      if (state.species) {
        note.innerHTML = `Showing ${sp(state.species).html} · <a href="#/molecule/${encodeURIComponent(state.species)}">molecule page</a> <button type="button">Clear</button>`;
        note.querySelector("button").onclick = () => selectSpecies(null);
      }
      app.querySelectorAll(".chip-like").forEach((c) => { const on = c.dataset.species === state.species; c.classList.toggle("selected", on); c.setAttribute("aria-pressed", String(on)); });
    };
    const scrollToRecords = () => document.getElementById("records").scrollIntoView({ behavior: "smooth", block: "start" });
    const selectSpecies = (k) => { state.species = state.species === k ? null : k; renderRecords(); };
    wireFacts(app);
    app.querySelectorAll(".chip-like").forEach((c) => c.addEventListener("click", () => { selectSpecies(c.dataset.species); scrollToRecords(); }));
    app.querySelectorAll("#timeline th[data-species]").forEach((g) => g.addEventListener("click", (ev) => {
      if (ev.target.closest(".iso-toggle")) return;
      state.species = null; selectSpecies(g.dataset.species); scrollToRecords();
    }));
    app.querySelectorAll("#timeline .iso-toggle").forEach((b) => b.addEventListener("click", () => {
      const open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", String(open));
      app.querySelectorAll(`#timeline tr[data-iso-of="${CSS.escape(b.dataset.parent)}"]`).forEach((r) => { r.hidden = !open; });
    }));
    app.querySelectorAll("#status-seg button").forEach((b) => b.addEventListener("click", () => {
      state.status = b.dataset.status;
      app.querySelectorAll("#status-seg button").forEach((x) => x.classList.toggle("on", x === b));
      renderRecords();
    }));
    wireTooltips(app.querySelector(".star-hero"));
    // the history charts exist only for stars with two papers or more
    ["growth", "timeline"].forEach((id) => { const el = document.getElementById(id); if (el) wireTooltips(el); });
    app.querySelectorAll("#growth-seg button").forEach((b) => b.addEventListener("click", () => {
      const box = document.getElementById("growth");
      box.innerHTML = growthSVG(agg, historyPapers(agg), b.dataset.only === "1");
      wireTooltips(box);
      app.querySelectorAll("#growth-seg button").forEach((x) => { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", String(x === b)); });
    }));
    renderRecords();
  }

  function molMetaChips(m) {
    const chips = [];
    if (m.mass) chips.push(`<span class="mchip"><span class="k">Mass</span>${m.mass.toFixed(3)} u</span>`);
    chips.push(m.molecular_class ? `<span class="mchip"><span class="k">Class</span>${esc(m.name)}</span>`
      : `<span class="mchip"><span class="k">Atoms</span>${m.n_atoms} · ${esc(m.shape)}${m.cyclic ? ", cyclic" : ""}</span>`);
    chips.push(`<span class="mchip"><span class="k">Elements</span>${(m.elements || []).map(esc).join(" ")}</span>`);
    if (m.charge) chips.push(`<span class="mchip"><span class="k">Charge</span>${m.charge > 0 ? "cation" : "anion"} (${m.charge > 0 ? "+" : "−"})</span>`);
    if ((m.isotopes || []).length) chips.push(`<span class="mchip"><span class="k">Rare isotopes</span>${m.isotopes.map((i) => esc(i).replace(/^(\d+)/, "<sup>$1</sup>")).join(", ")}</span>`);
    return chips.join("");
  }

  // how many stars have a record of the species, by each star's best status (one dot per star does not scale)
  function starCounts(key) {
    const best = new Map();
    for (const r of A.records) {
      if (r.species !== key) continue;
      const cur = best.get(r.star);
      if (!cur || RANK[r.status] < RANK[cur]) best.set(r.star, r.status);
    }
    const n = { detected: 0, tentative: 0, not_detected: 0 };
    for (const st of best.values()) n[st]++;
    const parts = Object.keys(n).filter((st) => n[st]).map((st) =>
      `<span class="sc" title="${esc(STATUS_SHORT[st])}: ${plural(n[st], "star")}">${glyph(st)}${n[st]}</span>`);
    return `<span class="star-counts">${parts.join("")}<span class="small muted">${best.size === 1 ? "star" : "stars"}</span></span>`;
  }

  function viewMolecules() {
    // one flat list in family order, so a page can span families; each page is grouped again under family headings
    const items = FAMILIES.flatMap((f) => aggregate(A.records).filter((a) => sp(a.key).family === f)
      .sort((a, b) => sp(a.key).parent.localeCompare(sp(b.key).parent) || sp(a.key).isotopologue - sp(b.key).isotopologue));
    const href = (a) => `#/molecule/${encodeURIComponent(a.key)}`;
    const nameOf = (m) => esc(m.name || (m.isotopologue ? `isotopologue of ${m.parent}` : ""));
    const metaOf = (m) => m.molecular_class ? "molecular class" : `${m.mass ? `${m.mass.toFixed(2)} u · ` : ""}${m.n_atoms} atoms${m.charge ? " · ion" : ""}`;
    // the shade follows the best status any paper reports, as on the star pages
    const card = (a) => {
      const m = sp(a.key);
      return `<a class="card mol-card ${a.status}" style="--fam:${famVar(m.family)}" href="${href(a)}">
        <div class="f">${m.html}</div>
        <div class="n">${nameOf(m)}</div>
        <div class="mol-card-meta">${metaOf(m)}</div>
        <div class="mol-card-foot">${starCounts(a.key)}<span class="small muted">${plural(a.papers.size, "paper")}</span></div>
      </a>`;
    };
    const cardsHTML = (page) => FAMILIES.map((f) => {
      const list = page.filter((a) => sp(a.key).family === f);
      return list.length ? `<section style="margin-top:26px"><h3 style="margin-bottom:12px;display:flex;align-items:center;gap:8px"><span class="fam-swatch" style="background:${famVar(f)}"></span>${f}</h3>
        <div class="mol-grid">${list.map(card).join("")}</div></section>` : "";
    }).join("");
    const listHTML = (page) => `<div class="card" style="margin-top:26px"><div class="table-wrap"><table class="star-list mol-list">
      <thead><tr><th>Species</th><th>Family</th><th>Properties</th><th>Stars with a record</th><th class="num">Papers</th></tr></thead>
      <tbody>${page.map((a) => {
        const m = sp(a.key);
        return `<tr data-href="${href(a)}" class="${a.status}">
          <td><a class="mol-list-name" href="${href(a)}"><span class="f">${m.html}</span><span class="small muted">${nameOf(m)}</span></a></td>
          <td class="small"><span class="fam-swatch" style="background:${famVar(m.family)}"></span> ${esc(m.family)}</td>
          <td class="small muted">${metaOf(m)}</td>
          <td>${starCounts(a.key)}</td>
          <td class="num">${a.papers.size}</td>
        </tr>`;
      }).join("")}</tbody></table></div></div>`;
    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Molecules</div>
      <div class="toolbar"><h1 style="margin:0">Molecules</h1>${layoutSeg()}</div>
      <p class="lede" style="margin:10px 0 18px">Every species and isotopologue with at least one record in the atlas. Each entry counts the stars with a record of the species, by the best status any paper reports: detected, tentative, or upper limits only. Stars without a record are not counted.</p>
      <div style="max-width:520px;margin-bottom:26px">${searchBox("mq", "Filter molecules…", true)}</div>
      <div id="mol-list"></div>`;
    const root = document.getElementById("mol-list"), state = { page: 0 };
    const input = document.getElementById("mq");
    const termsOf = (a) => { const m = sp(a.key); return [m.key, m.parent, m.name, m.family].filter(Boolean).map(norm); };
    let layout = "cards";
    const render = (lay = layout) => {
      layout = lay;
      const q = norm(input.value);
      const shown = q ? items.filter((a) => termsOf(a).some((t) => t.includes(q))) : items;
      if (!shown.length) { root.innerHTML = `<div class="empty" style="margin-top:26px">No molecule matches this filter.</div>`; return; }
      const page = pageOf(shown, state);
      root.innerHTML = (layout === "list" ? listHTML(page) : cardsHTML(page)) + pagerHTML(state, shown.length, "species");
      root.querySelectorAll("tr[data-href]").forEach((tr) => tr.addEventListener("click", (e) => {
        if (!e.target.closest("a, button")) location.hash = tr.dataset.href;
      }));
      wirePager(root, state, render);
    };
    input.addEventListener("input", () => { state.page = 0; render(); });
    wireLayout(render, "cse-mol-layout");
  }

  function viewMolecule(key) {
    const m = A.species[key];
    if (!m) { app.innerHTML = `<h1>Unknown molecule</h1><p class="lede">No records for “${esc(key)}” yet.</p>`; return; }
    const recs = A.records.filter((r) => r.species === key).sort((a, b) => a.year - b.year);
    const related = Object.values(A.species).filter((s) => s.parent === m.parent && s.key !== key);
    const curated = A.stars.filter((s) => s.status === "curated");
    const perStar = curated.map((s) => {
      const rs = recs.filter((r) => r.star === s.id);
      return {
        s, rs, best: rs.length ? aggregate(rs)[0].status : null,
        trans: [...new Set(rs.flatMap((r) => r.transitions || []))],
        fac: [...new Set(rs.map((r) => r.facility).filter(Boolean))],
      };
    });
    const nDet = perStar.filter((p) => p.best === "detected").length;
    const years = recs.map((r) => r.year);
    const transitions = new Map();
    // normalise spelling variants ("J = 5 → 4", "J=5–4") so one transition is one chip
    const normT = (t) => t.replace(/\(.*?\)/g, "").replace(/\s+/g, "").replace(/→|–|—|−/g, "-").replace(/_/g, "");
    for (const r of recs) for (const t of r.transitions || []) {
      const k = normT(t);
      if (!k) continue;
      const e = transitions.get(k) || { stars: new Set(), best: new Map(), fac: new Set(), spell: new Map() };
      e.stars.add(r.star);
      const cur = e.best.get(r.star);
      if (!cur || RANK[r.status] < RANK[cur]) e.best.set(r.star, r.status);
      if (r.facility) e.fac.add(r.facility);
      e.spell.set(t.trim(), (e.spell.get(t.trim()) || 0) + 1);
      transitions.set(k, e);
    }
    // shown as written: the most frequent spelling of each merged transition
    const label = (e) => [...e.spell.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))[0][0];
    const transRow = ([, e]) => {
      const n = { detected: 0, tentative: 0, not_detected: 0 };
      for (const st of e.best.values()) n[st]++;
      const stars = [...e.best.entries()].map(([id, st]) => [byId[id], st]).sort((a, b) => RANK[a[1]] - RANK[b[1]] || a[0].name.localeCompare(b[0].name));
      const others = [...e.spell.keys()].filter((x) => x !== label(e));
      return `<tr>
        <td><span class="tname">${esc(label(e))}</span>${others.length ? `<div class="small muted">also written ${others.map(esc).join("; ")}</div>` : ""}</td>
        <td class="num" style="white-space:nowrap">${Object.keys(n).filter((st) => n[st]).map((st) => `<span class="sc" title="${esc(STATUS_SHORT[st])}">${glyph(st)}${n[st]}</span>`).join(" ")}</td>
        <td class="small">${["detected", "tentative", "not_detected"].filter((g) => n[g]).map((g) => `<div>${g === "detected" ? "" : `<span class="muted">${STATUS_SHORT[g]}:</span> `}${stars.filter(([, status]) => status === g).map(([st]) => `<a href="#/star/${st.id}?species=${encodeURIComponent(key)}">${esc(st.name)}</a>`).join(", ")}</div>`).join("")}</td>
        <td class="small muted">${esc([...e.fac].join("; "))}</td></tr>`;
    };
    const ratios = recs.flatMap((r) => (r.quantities || []).filter((q) => q.kind === "isotopic_ratio" || q.kind === "abundance_ratio").map((q) => ({ r, q })));

    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / <a href="#/molecules">Molecules</a> / ${m.html}</div>
      <div class="mol-hero card" style="--fam:${famVar(m.family)}">
        <div class="mol-hero-main">
          <div class="eyebrow" style="display:flex;align-items:center;gap:8px"><span class="fam-swatch" style="background:${famVar(m.family)}"></span>${esc(m.family)}${m.isotopologue ? " · isotopologue" : ""}</div>
          <div class="mol-hero-formula">${m.html}</div>
          <div class="lede" style="margin-top:2px">${esc(m.name || (m.isotopologue ? `Isotopologue of ${m.parent}` : ""))}</div>
          <div class="mchips">${molMetaChips(m)}</div>
          ${related.length || m.isotopologue ? `<div class="small" style="margin-top:14px">${m.isotopologue && A.species[m.parent] ? `Parent: <a href="#/molecule/${encodeURIComponent(m.parent)}">${A.species[m.parent].html}</a>` : ""}${related.filter((r) => r.key !== m.parent).length ? `${m.isotopologue && A.species[m.parent] ? " · " : ""}${m.isotopologue ? "Other isotopologues" : "Isotopologues"}: ${related.filter((r) => r.key !== m.parent).map((r) => `<a href="#/molecule/${encodeURIComponent(r.key)}">${r.html}</a>`).join(" · ")}` : ""}</div>` : ""}
        </div>
        <div class="mol-hero-side">
          <div class="mstat"><div class="v">${nDet}<span class="muted"> / ${curated.length}</span></div><div class="l">curated stars with a detection</div></div>
          <div class="mstat"><div class="v">${new Set(recs.map((r) => r.bibcode)).size}</div><div class="l">papers · ${recs.length} records</div></div>
          <div class="mstat"><div class="v">${years.length ? Math.min(...years) : "—"}</div><div class="l">earliest report in the corpus</div></div>
          <div class="mstat"><div class="v">${transitions.size}</div><div class="l">distinct transitions</div></div>
        </div>
      </div>

      <section>
        <h2>Across the stars</h2>
        <div class="card"><div class="table-wrap"><table>
          <thead><tr><th>Star</th><th>Status</th><th>Papers</th><th>Transitions</th><th>Facilities</th></tr></thead>
          <tbody>${perStar.filter((p) => p.best).sort((a, b) => RANK[a.best] - RANK[b.best] || new Set(b.rs.map((r) => r.bibcode)).size - new Set(a.rs.map((r) => r.bibcode)).size || a.s.name.localeCompare(b.s.name)).map((p) => `<tr>
            <td><span class="star-cell"><span class="dot detected" style="--c:${starColor(p.s)}"></span><a href="#/star/${p.s.id}?species=${encodeURIComponent(key)}">${esc(p.s.name)}</a></span><div class="small muted">${esc(p.s.type)}</div></td>
            <td>${p.best ? `<span class="status-cell">${glyph(p.best)}${STATUS_SHORT[p.best]}</span>` : `<span class="muted">No record</span>`}</td>
            <td class="num">${p.best ? new Set(p.rs.map((r) => r.bibcode)).size : "—"}</td>
            <td class="small">${esc(p.trans.join("; ")) || "—"}</td>
            <td class="small muted">${esc(p.fac.join("; ")) || "—"}</td></tr>`).join("")}</tbody></table></div></div>
        ${perStar.some((p) => !p.best) ? `<details class="small" style="margin-top:8px"><summary class="muted">No record for ${plural(perStar.filter((p) => !p.best).length, "curated star")}</summary><p style="margin:6px 0 0">${perStar.filter((p) => !p.best).map((p) => `<a href="#/star/${p.s.id}">${esc(p.s.name)}</a>`).join(", ")}.</p></details>` : ""}
        <p class="small muted" style="margin-top:8px">Stars are compared by what was found. Reported values stay with their papers (records below), because methods and assumptions differ. “No record” means no curated paper reports the species for that star, not that it was searched for and missed: <a href="#/compare?stars=${perStar.filter((p) => p.best).slice(0, 8).map((p) => encodeURIComponent(p.s.id)).join(",")}&amp;band=b6">compare within a band</a> to see which stars were observed where.</p>
      </section>

      ${transitions.size ? `<section><h2>Observed transitions</h2>
        <div class="card"><div class="table-wrap"><table>
          <thead><tr><th>Transition</th><th>Stars</th><th>Toward</th><th>Facilities</th></tr></thead>
          <tbody>${[...transitions.entries()].sort((a, b) => b[1].stars.size - a[1].stars.size || label(a[1]).localeCompare(label(b[1]))).map(transRow).join("")}</tbody></table></div></div>
        <p class="small muted" style="margin-top:8px">Each transition as the papers write it (spelling variants merged), with the stars toward which it was detected, tentatively detected or searched for without a detection.</p></section>` : ""}

      ${ratios.length ? `<section><h2>Ratios involving ${m.html}</h2><div class="ratios">${ratios.map(({ r, q }) => `<div class="ratio">
          <div class="ratio-v">${({ upper: "&lt; ", lower: "&gt; ", approx: "≈ " }[q.limit] || "")}${sci(q.value)}</div>
          <div class="ratio-what">${esc(q.unit || "")}</div>
          <div class="ratio-src small muted">${esc(byId[r.star].name)} · ${esc(paperOf[r.bibcode].label)}</div></div>`).join("")}</div></section>` : ""}

      <section>
        <h2>Records <span class="muted" style="font-size:16px">· ${recs.length}</span></h2>
        <div class="card" id="records">${recordsTable(recs, { showSpecies: false })}</div>
      </section>`;
    wireTable(app);
  }

  // ---------- visualizations ----------
  // Summary graphics of the inventories. Counts and presence only: no quantity from a paper is placed on an axis.
  // Stars per species within a selection: every star is counted, so "no record" is drawn, not dropped.
  // Status is the best any paper reports for the star; a non-detection in another paper is kept for the tooltip.
  function coverageBarsHTML(stars, iso, sort, all, emission = "any") {
    const ids = new Set(stars.map((s) => s.id)), N = stars.length;
    const by = new Map();
    for (const r of A.records) {
      if (!ids.has(r.star) || (!iso && sp(r.species).isotopologue) || !chemistry.emissionMatches(r, emission)) continue;
      const m = by.get(r.species) || new Map();
      const e = m.get(r.star) || { best: r.status, nd: false };
      if (RANK[r.status] < RANK[e.best]) e.best = r.status;
      if (r.status === "not_detected") e.nd = true;
      m.set(r.star, e);
      by.set(r.species, m);
    }
    const items = [...by.entries()].map(([k, m]) => {
      const n = { detected: 0, tentative: 0, not_detected: 0 };
      let conflict = 0;
      for (const e of m.values()) { n[e.best]++; if (e.best !== "not_detected" && e.nd) conflict++; }
      return { k, n, recorded: m.size, conflict };
    });
    const cmp = sort === "recorded"
      ? (a, b) => b.recorded - a.recorded || b.n.detected - a.n.detected
      : (a, b) => b.n.detected - a.n.detected || b.n.tentative - a.n.tentative || b.recorded - a.recorded;
    items.sort((a, b) => cmp(a, b) || a.k.localeCompare(b.k));
    const shown = all ? items : items.slice(0, 20);
    const w = (x) => `${(x / N * 100).toFixed(2)}%`;
    const rows = shown.map(({ k, n, recorded, conflict }) => {
      const seg = (st) => n[st] ? `<span class="mb-seg ${st}" style="width:${w(n[st])}"></span>` : "";
      const none = N - recorded;
      const tip = `<b>${sp(k).html}</b> · ${plural(N, "star")} in the selection<br>`
        + ["detected", "tentative", "not_detected"].filter((st) => n[st]).map((st) => `${STATUS_SHORT[st]}: ${plural(n[st], "star")}`).join("<br>")
        + `<br>No record: ${plural(none, "star")}`
        + (conflict ? `<br><span class="muted">${plural(conflict, "star")} also with a non-detection in another paper</span>` : "");
      return `<a class="mb-row" href="#/molecule/${encodeURIComponent(k)}" data-tip="${esc(tip)}">
        <span class="mb-name">${sp(k).html}</span>
        <span class="mb-track cov-track">${seg("detected")}${seg("tentative")}${seg("not_detected")}${none ? `<span class="mb-seg cov-none" style="width:${w(none)}"></span>` : ""}</span>
        <span class="mb-n">${n.detected}<span class="muted"> / ${recorded}</span></span></a>`;
    }).join("");
    return { html: `<div class="mb">${rows}</div>`, more: items.length - shown.length, total: items.length };
  }

  // The searches each star has in the atlas: { obs: [{ p, o }], uncovered: papers extracted before searches were recorded }.
  const SEARCHES = (() => {
    const m = new Map();
    for (const p of A.papers) for (const [sid, b] of Object.entries(p.by_star || {})) {
      if (b.status !== "done") continue;
      const e = m.get(sid) || { obs: [], uncovered: 0 };
      if (b.has_coverage) for (const o of b.observations || []) e.obs.push({ p, o });
      else e.uncovered++;
      m.set(sid, e);
    }
    return m;
  })();
  const GHZ_FROM = { lines: "band read from the line names", facility: "band read from the facility name", band: "band read from the band name" };

  // Bands where each star has a recorded search, per class and per star. A search counts in a band when its coverage,
  // read into GHz by build_site.py, falls in it. Searches only: what was looked at, not what was found.
  function searchGridHTML(stars) {
    const searched = (s, band) => (SEARCHES.get(s.id)?.obs || []).filter(({ o }) => inBand(o, band));
    const hasAny = (s) => (SEARCHES.get(s.id)?.obs || []).some(({ o }) => (o.ghz || []).length);
    const shade = (f) => f ? `style="background:color-mix(in srgb, var(--accent) ${Math.round(12 + f * 63)}%, transparent)${f > 0.55 ? ";color:#fff" : ""}"` : "";
    const typesOf = (list) => [...new Set(list.map((s) => s.type))].sort((a, b) => list.filter((s) => s.type === b).length - list.filter((s) => s.type === a).length || a.localeCompare(b));
    const counted = stars.filter(inClassStats), types = typesOf(stars);
    const summaryRow = (label, list) => {
      const withS = list.filter(hasAny);
      const cells = BANDS.map((band) => {
        const n = list.filter((s) => searched(s, band).length).length;
        const tip = `<b>${esc(label)}</b> · ${esc(band.label)} (${esc(band.long)})<br>${n} of ${plural(withS.length, "star")} with a located search`;
        return `<td class="mx sg" ${shade(withS.length ? n / withS.length : 0)} data-tip="${esc(tip)}">${n || `<span class="dash">·</span>`}</td>`;
      }).join("");
      return `<tr><th scope="row">${esc(label)}</th><td class="mx sg-n">${withS.length}<span class="muted"> / ${list.length}</span></td>${cells}</tr>`;
    };
    const head = `<thead><tr><th></th><th title="Stars with at least one search whose band could be read, out of stars in the class">Stars searched</th>${BANDS.map((b) => `<th title="${esc(b.long)}">${esc(b.label)}</th>`).join("")}</tr></thead>`;
    const summary = `<table class="matrix sg-grid">${head}<tbody>${summaryRow("All classes", counted)}${typesOf(counted).map((t) => summaryRow(t, counted.filter((s) => s.type === t))).join("")}</tbody></table>`;

    const starRow = (s) => {
      const e = SEARCHES.get(s.id) || { obs: [], uncovered: 0 };
      const cells = BANDS.map((band) => {
        const hits = searched(s, band);
        if (!hits.length) return `<td class="mx sg"><span class="dash" aria-label="no search">·</span></td>`;
        const papers = [...new Set(hits.map(({ p }) => p.bibcode))];
        const lines = hits.slice(0, 8).map(({ p, o }) => `${esc(p.label || p.bibcode)} · ${esc(o.facility)}${o.spectral_coverage ? `: ${esc(o.spectral_coverage)}` : ""}${GHZ_FROM[o.ghz_from] ? ` <span class="muted">(${GHZ_FROM[o.ghz_from]})</span>` : ""}`);
        const tip = `<b>${esc(s.name)}</b> · ${esc(band.label)}<br>${lines.join("<br>")}${hits.length > 8 ? `<br><span class="muted">and ${hits.length - 8} more</span>` : ""}`;
        return `<td class="mx sg" ${shade(Math.min(papers.length, 4) / 4)} data-tip="${esc(tip)}"><a href="#/star/${encodeURIComponent(s.id)}" aria-label="${esc(`${band.label}: ${plural(papers.length, "paper")}`)}">${papers.length}</a></td>`;
      }).join("");
      const note = e.uncovered ? ` <span class="muted small" title="Papers extracted before searches were recorded (2026-09-30)">+${e.uncovered} unrecorded</span>` : "";
      return `<tr><th scope="row"><a href="#/star/${encodeURIComponent(s.id)}">${esc(s.name)}</a>${note}</th><td class="mx sg-n">${e.obs.length}</td>${cells}</tr>`;
    };
    const rows = types.map((t) => {
      const list = stars.filter((s) => s.type === t && SEARCHES.has(s.id))
        .sort((a, b) => BANDS.filter((band) => searched(b, band).length).length - BANDS.filter((band) => searched(a, band).length).length || a.name.localeCompare(b.name));
      return list.length ? `<tr class="fam-head"><th colspan="${BANDS.length + 2}">${esc(t)} <span class="muted">· ${list.length}</span></th></tr>${list.map(starRow).join("")}` : "";
    }).join("");
    const perStar = `<table class="matrix sg-grid"><thead><tr><th></th><th title="Searches recorded for the star">Searches</th>${BANDS.map((b) => `<th title="${esc(b.long)}">${esc(b.label)}</th>`).join("")}</tr></thead><tbody>${rows}</tbody></table>`;
    return { summary, perStar };
  }

  // Spectral coverage per class: for each frequency bin (log scale, 1 GHz to 4 PHz), the share of the class's stars with a
  // located search reaching into it. Searches only, as read into GHz by build_site.py; a narrow window fills its whole bin,
  // and a search beyond either end is drawn in the end bin, so the chart counts the same stars as the table of bands.
  const SPECTRUM = { lo: 0, hi: 6.6, bins: 132 };  // log10 GHz
  const fmtFreq = (ghz) => ghz < 1e3 ? `${+ghz.toPrecision(2)} GHz` : ghz < 1e6 ? `${+(ghz / 1e3).toPrecision(2)} THz` : `${+(ghz / 1e6).toPrecision(2)} PHz`;
  const fmtWave = (ghz) => { const mm = 299.792458 / ghz; return mm >= 10 ? `${+(mm / 10).toPrecision(2)} cm` : mm >= 1 ? `${+mm.toPrecision(2)} mm` : mm >= 1e-3 ? `${+(mm * 1e3).toPrecision(2)} µm` : `${+(mm * 1e6).toPrecision(2)} nm`; };
  function coverageSpectrumSVG(stars) {
    const { lo, hi, bins } = SPECTRUM, step = (hi - lo) / bins;
    const binsOf = new Map(stars.map((s) => {
      const on = new Set();
      for (const { o } of SEARCHES.get(s.id)?.obs || []) for (const [a, b] of o.ghz || []) {
        const bin = (f) => Math.min(bins - 1, Math.max(0, Math.floor((Math.log10(f) - lo) / step)));
        const i0 = bin(a), i1 = bin(b);
        for (let i = i0; i <= i1; i++) on.add(i);
      }
      return [s.id, on];
    }));
    const types = [...new Set(stars.map((s) => s.type))].sort((a, b) => stars.filter((s) => s.type === b).length - stars.filter((s) => s.type === a).length || a.localeCompare(b));
    const rows = [["All classes", stars], ...types.map((t) => [t, stars.filter((s) => s.type === t)])];
    const W = 920, L = 236, R = 12, T = 30, rowH = 22, B = 48, H = T + rows.length * rowH + B;
    const X = (logf) => L + (logf - lo) / (hi - lo) * (W - L - R);
    let g = "";
    for (const d of DOMAINS) {  // the wavelength domains of the telescope chart
      const x0 = X(Math.max(lo, Math.log10(Math.max(d.lo, 1)))), x1 = X(Math.min(hi, Math.log10(d.hi)));
      if (d.lo > 1) g += `<line class="cs-domain" x1="${x0}" x2="${x0}" y1="${T - 18}" y2="${T + rows.length * rowH}"/>`;
      g += `<text class="axis-label" x="${(x0 + x1) / 2}" y="${T - 8}" text-anchor="middle">${esc(d.label)}</text>`;
    }
    rows.forEach(([label, list], j) => {
      const y = T + j * rowH, searched = list.filter((s) => binsOf.get(s.id).size);
      g += `<text class="cs-label${j ? "" : " all"}" x="${L - 64}" y="${y + 15}" text-anchor="end">${esc(label)}</text><text class="axis-label" x="${L - 8}" y="${y + 15}" text-anchor="end">${searched.length}/${list.length}</text>`;
      const n = Array.from({ length: bins }, (_, i) => searched.filter((s) => binsOf.get(s.id).has(i)).length);
      for (let i = 0; i < bins;) {  // one rect per run of bins with the same count
        let k = i;
        while (k + 1 < bins && n[k + 1] === n[i]) k++;
        if (n[i]) {
          const f = n[i] / searched.length, f0 = 10 ** (lo + i * step), f1 = 10 ** (lo + (k + 1) * step);
          const tip = `<b>${esc(label)}</b> · ${fmtFreq(f0)}–${fmtFreq(f1)} (${fmtWave(f1)}–${fmtWave(f0)})<br>${n[i]} of ${plural(searched.length, "star")} with a located search reach into this range`;
          g += `<rect class="cs-cell" x="${X(lo + i * step)}" y="${y + 3}" width="${X(lo + (k + 1) * step) - X(lo + i * step)}" height="${rowH - 6}" style="fill:color-mix(in srgb, var(--accent) ${Math.round(20 + f * 80)}%, var(--surface))" data-tip="${esc(tip)}"/>`;
        }
        i = k + 1;
      }
    });
    for (let d = Math.ceil(lo); d <= hi; d++) {
      const x = X(d), yb = T + rows.length * rowH;
      g += `<line class="axis" x1="${x}" x2="${x}" y1="${yb}" y2="${yb + 4}"/><text class="axis-label" x="${x}" y="${yb + 17}" text-anchor="middle">${fmtFreq(10 ** d)}</text><text class="axis-label muted-label" x="${x}" y="${yb + 34}" text-anchor="middle">${fmtWave(10 ** d)}</text>`;
    }
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Share of stars per class with a search covering each frequency range">${g}</svg>`;
  }

  // Distinct species detected toward any star in the atlas, by the publication year of the first paper that reports a
  // detection. First in the atlas, not first ever: earlier papers may be outside the search.
  function speciesOverTimeSVG(iso, stars = null, emission = "any") {
    const ids = stars && new Set(stars.map((s) => s.id));
    const first = new Map();  // species -> { year, recs }
    for (const r of A.records) {
      if (r.status !== "detected" || (!iso && sp(r.species).isotopologue) || (ids && !ids.has(r.star)) || !chemistry.emissionMatches(r, emission)) continue;
      const e = first.get(r.species);
      if (!e || r.year < e.year) first.set(r.species, { year: r.year, recs: [r] });
      else if (r.year === e.year) e.recs.push(r);
    }
    const years = timelineYears();
    if (!first.size || !years.length) return `<p class="muted small">No detections yet.</p>`;
    const y0 = years[0].year, y1 = years[years.length - 1].year;
    const byYear = new Map();
    for (const [k, e] of first) (byYear.get(e.year) || byYear.set(e.year, []).get(e.year)).push({ k, e });
    const total = first.size, stepY = total <= 50 ? 10 : 20, top = Math.ceil(total / stepY) * stepY;
    const W = 920, H = 320, L = 44, R = 70, T = 14, B = 54;
    const colW = (W - L - R) / (y1 - y0 + 1);
    const X = (yr) => L + (yr - y0 + 0.5) * colW, Y = (v) => T + (1 - v / top) * (H - T - B);
    let g = "";
    for (const yr of years) if (yr.open) g += `<rect class="fr-open" x="${X(yr.year) - colW / 2}" y="${T}" width="${colW}" height="${H - T - B}"><title>${yr.year}: ${esc(yr.open)}</title></rect>`;
    for (let v = 0; v <= top; v += stepY) g += `<line class="gridline" x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}"/><text class="axis-label" x="${L - 8}" y="${Y(v) + 4}" text-anchor="end">${v}</text>`;
    for (let yr = Math.ceil(y0 / 5) * 5; yr <= y1; yr += 5) g += `<text class="axis-label" x="${X(yr)}" y="${H - B + 18}" text-anchor="middle">${yr}</text>`;
    let n = 0, path = `M${X(y0) - colW / 2},${Y(0)}`, dots = "";
    const maxNew = Math.max(...[...byYear.values()].map((l) => l.length));
    for (let yr = y0; yr <= y1; yr++) {
      const list = byYear.get(yr) || [];
      if (list.length) {
        path += ` H${X(yr)} V${Y(n + list.length)}`;
        n += list.length;
        const tip = `<b>${yr}</b> · ${plural(list.length, "species")} first detected in the atlas (${n} in all)<br>` + list.slice(0, 12).map(({ k, e }) => {
          const stars = [...new Set(e.recs.map((r) => byId[r.star]?.name || r.star))], papers = [...new Set(e.recs.map((r) => paperOf[r.bibcode]?.label || r.bibcode))];
          const tel = [...new Set(e.recs.flatMap((r) => r.telescopes || []))];
          return `${sp(k).html} <span class="muted">· ${esc(stars.slice(0, 3).join(", "))}${stars.length > 3 ? "…" : ""} · ${esc(papers.join(", "))}${tel.length ? ` · ${esc(tel.join(", "))}` : ""}</span>`;
        }).join("<br>") + (list.length > 12 ? `<br><span class="muted">and ${list.length - 12} more</span>` : "");
        const r = 3 + 6 * Math.sqrt(list.length / maxNew);
        dots += `<g data-tip="${esc(tip)}"><circle class="sot-dot" cx="${X(yr)}" cy="${Y(n)}" r="${r.toFixed(1)}"/><rect class="hit" x="${X(yr) - colW / 2}" y="${T}" width="${colW}" height="${H - T - B}"/></g>`;
      }
    }
    path += ` H${X(y1) + colW / 2}`;
    g += `<path class="ppy-line" d="${path}" fill="none"/>${dots}`;
    g += `<text class="axis-label" x="${X(y1) + colW / 2 + 6}" y="${Y(total) + 4}">${plural(total, "species")}</text>`;
    g += `<text class="axis-title" transform="translate(12,${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">Species detected (cumulative)</text>`;
    g += sizeKey(L, H - 10, [...new Set([1, Math.round(maxNew / 2), maxNew])], (k) => 3 + 6 * Math.sqrt(k / maxNew), "Species added in the year", "sot-dot");
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Cumulative number of species detected in the atlas by publication year">${g}</svg>`;
  }

  // A key of dot sizes in an SVG chart: `title`, then a dot per value with its number, from (x, y) (the dots' baseline).
  function sizeKey(x, y, values, radius, title, cls) {
    let out = `<text class="axis-label" x="${x}" y="${y}" text-anchor="start">${esc(title)}</text>`, cx = x + 7 * title.length + 10;
    for (const v of values) {
      const r = radius(v);
      out += `<circle class="${cls}" cx="${(cx + r).toFixed(1)}" cy="${(y - 4).toFixed(1)}" r="${r.toFixed(1)}"/><text class="axis-label" x="${(cx + 2 * r + 4).toFixed(1)}" y="${y}">${v}</text>`;
      cx += 2 * r + 4 + 7 * String(v).length + 14;
    }
    return out;
  }

  // What the audit checked and against which text: quotes found in the paper, numbers found in their quote, and whether
  // that text was typeset or OCR. A quote that is found shows that the text exists, not that it was read right.
  function trustHTML() {
    const src = (bib) => paperOf[bib]?.text_source || "text_layer";
    const values = A.records.flatMap((r) => r.audit?.values || []);
    const TEXT = [["text_layer", "typeset", "tr-typeset"], ["scan_ocr", "scan, publisher OCR", "tr-ocr"], ["scan_ocr_local", "scan, OCR by the atlas", "tr-ocrlocal"]];
    const rows = [
      ["Record quotes", A.records.length, [["found as written", A.records.filter((r) => /^exact/.test(r.audit?.quote?.verdict || "")).length, "tr-ok"],
        ["found with small differences", A.records.filter((r) => r.audit?.quote?.verdict === "fuzzy").length, "tr-warn"],
        ["not found", A.records.filter((r) => !/^exact|^fuzzy/.test(r.audit?.quote?.verdict || "")).length, "tr-bad"]]],
      ["Numbers in their quote", values.length, [["found", values.filter((v) => v.in_quote).length, "tr-ok"], ["not found", values.filter((v) => !v.in_quote).length, "tr-warn"]]],
      ["Records, by text read", A.records.length, TEXT.map(([k, l, c]) => [l, A.records.filter((r) => src(r.bibcode) === k).length, c])],
      ["Papers, by text read", A.papers.length, TEXT.map(([k, l, c]) => [l, A.papers.filter((p) => src(p.bibcode) === k).length, c])],
    ];
    return `<div class="tr">${rows.map(([label, N, segs]) => {
      const tip = `<b>${esc(label)}</b> · ${N}<br>${segs.filter(([, n]) => n).map(([l, n]) => `${esc(l)}: ${n} (${(n / N * 100).toFixed(1)}%)`).join("<br>")}`;
      return `<div class="tr-row" data-tip="${esc(tip)}"><span class="tr-name">${esc(label)}</span>
        <span class="mb-track">${segs.filter(([, n]) => n).map(([, n, c]) => `<span class="mb-seg ${c}" style="width:${(n / N * 100).toFixed(2)}%"></span>`).join("")}</span>
        <span class="tr-legend small muted">${segs.map(([l, n, c]) => `<span><span class="mb-key ${c}"></span>${n.toLocaleString("en-US")} ${esc(l)}</span>`).join("")}</span></div>`;
    }).join("")}</div>`;
  }


  // First record of each species toward each star, by publication year: the year a paper in the atlas first reports it
  // (detected or tentative). Years still open in the atlas are shaded; "first in the atlas" is not "first ever".
  function firstRecordsSVG(stars, iso) {
    const ids = new Set(stars.map((s) => s.id));
    const first = new Map();  // species -> star -> { year, recs }
    for (const r of A.records) {
      if (!ids.has(r.star) || r.status === "not_detected" || (!iso && sp(r.species).isotopologue)) continue;
      const m = first.get(r.species) || new Map();
      const e = m.get(r.star);
      if (!e || r.year < e.year) m.set(r.star, { year: r.year, recs: [r] });
      else if (r.year === e.year) e.recs.push(r);
      first.set(r.species, m);
    }
    const species = [...first.entries()].map(([k, m]) => ({ k, m, n: m.size }))
      .sort((a, b) => b.n - a.n || a.k.localeCompare(b.k)).slice(0, 18);
    const years = timelineYears();
    if (!species.length || !years.length) return `<p class="muted small">No detections in this selection.</p>`;
    const y0 = years[0].year, y1 = years[years.length - 1].year;
    const rowH = 26, L = 78, R = 14, T = 8, B = 54, W = 920, H = T + species.length * rowH + B;
    const x = (yr) => L + (yr - y0 + 0.5) / (y1 - y0 + 1) * (W - L - R);
    const colW = (W - L - R) / (y1 - y0 + 1);
    const svgText = (html) => html.replace(/<sup>(.*?)<\/sup>/g, '<tspan baseline-shift="super" font-size="9">$1</tspan>')
      .replace(/<sub>(.*?)<\/sub>/g, '<tspan baseline-shift="sub" font-size="9">$1</tspan>').replace(/<i>(.*?)<\/i>/g, "$1");
    let g = "";
    for (const yr of years) if (yr.open) g += `<rect class="fr-open" x="${x(yr.year) - colW / 2}" y="${T}" width="${colW}" height="${species.length * rowH}"><title>${yr.year}: ${esc(yr.open)}</title></rect>`;
    for (let yr = Math.ceil(y0 / 5) * 5; yr <= y1; yr += 5) g += `<line class="gridline" x1="${x(yr)}" x2="${x(yr)}" y1="${T}" y2="${T + species.length * rowH}"/><text class="axis-label" x="${x(yr)}" y="${H - B + 18}" text-anchor="middle">${yr}</text>`;
    const maxN = Math.max(...species.flatMap(({ m }) => { const c = new Map(); for (const e of m.values()) c.set(e.year, (c.get(e.year) || 0) + 1); return [...c.values()]; }));
    species.forEach(({ k, m, n }, i) => {
      const cy = T + i * rowH + rowH / 2;
      g += `<line class="fr-row" x1="${L}" x2="${W - R}" y1="${cy}" y2="${cy}"/>`;
      g += `<a href="#/molecule/${encodeURIComponent(k)}"><text class="fr-name" x="${L - 10}" y="${cy + 4}" text-anchor="end">${svgText(sp(k).html)}</text></a>`;
      const byYear = new Map();
      for (const [sid, e] of m) { const l = byYear.get(e.year) || []; l.push({ s: byId[sid], e }); byYear.set(e.year, l); }
      for (const [yr, list] of [...byYear].sort((a, b) => a[0] - b[0])) {
        const det = list.filter(({ e }) => e.recs.some((r) => r.status === "detected")).length;
        const claim = list.some(({ e }) => e.recs.some((r) => r.first_detection_claim));
        const r = 3 + 7 * Math.sqrt(list.length / maxN);
        const tip = `<b>${sp(k).html}</b> · ${yr}<br>${list.slice(0, 10).map(({ s, e }) => {
          const st = e.recs.some((r) => r.status === "detected") ? "" : " <span class=\"muted\">(tentative)</span>";
          const cl = e.recs.some((r) => r.first_detection_claim) ? " · <b>claimed first detection</b>" : "";
          return `${esc(s?.name || "?")}${st} <span class="muted">· ${esc([...new Set(e.recs.map((r) => paperOf[r.bibcode]?.label || r.bibcode))].join(", "))}</span>${cl}`;
        }).join("<br>")}${list.length > 10 ? `<br><span class="muted">and ${list.length - 10} more</span>` : ""}`;
        g += `<g data-tip="${esc(tip)}">${claim ? `<circle class="fr-claim" cx="${x(yr)}" cy="${cy}" r="${r + 3}"/>` : ""}<circle class="fr-dot${det ? "" : " tentative"}" cx="${x(yr)}" cy="${cy}" r="${r}"/></g>`;
      }
    });
    g += sizeKey(L, H - 12, [...new Set([1, Math.round(maxN / 2), maxN])], (n) => 3 + 7 * Math.sqrt(n / maxN), "Stars first recorded in the year", "fr-dot");
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Year of the first record of each species toward each star">${g}</svg>`;
  }

  // Species detected together: for each pair, the stars where both are detected (best status per star). Absence of a
  // pair means no star with both detections, not that one rules out the other; the tooltip gives the stars with a
  // record of both, which is the coverage behind the count.
  // `share`: each pair as a share of the rarer species' stars, both / min(A, B), instead of a count of stars
  function cooccurrenceHTML(stars, iso, emission = "any", share = false) {
    const ids = new Set(stars.map((s) => s.id));
    const best = new Map();  // species -> star -> best status
    for (const r of A.records) {
      if (!ids.has(r.star) || (!iso && sp(r.species).isotopologue) || !chemistry.emissionMatches(r, emission)) continue;
      const m = best.get(r.species) || new Map();
      if (!m.has(r.star) || RANK[r.status] < RANK[m.get(r.star)]) m.set(r.star, r.status);
      best.set(r.species, m);
    }
    const det = (k) => [...best.get(k)].filter(([, st]) => st === "detected").map(([sid]) => sid);
    const species = [...best.keys()].map((k) => ({ k, d: new Set(det(k)) })).filter((x) => x.d.size)
      .sort((a, b) => b.d.size - a.d.size || a.k.localeCompare(b.k)).slice(0, 16);
    if (species.length < 2) return `<p class="muted small">Fewer than two detected species in this selection.</p>`;
    const both = (a, b) => [...a.d].filter((sid) => b.d.has(sid));
    const max = Math.max(1, ...species.flatMap((a, i) => species.slice(0, i).map((b) => both(a, b).length)));
    const names = (list) => list.slice(0, 12).map((sid) => esc(byId[sid]?.name || sid)).join(", ") + (list.length > 12 ? `, and ${list.length - 12} more` : "");
    const rows = species.map((a, i) => {
      const cells = species.map((b, j) => {
        if (j > i) return `<td class="co-empty"></td>`;
        if (j === i) return `<td class="mx co-diag" data-tip="${esc(`<b>${sp(a.k).html}</b>: detected toward ${plural(a.d.size, "star")}`)}">${a.d.size}</td>`;
        const list = both(a, b);
        const recorded = [...best.get(a.k).keys()].filter((sid) => best.get(b.k).has(sid)).length;
        const rare = Math.min(a.d.size, b.d.size), sh = list.length / rare;
        const tip = `<b>${sp(a.k).html}</b> and <b>${sp(b.k).html}</b><br>Both detected toward ${plural(list.length, "star")}${list.length ? `: ${names(list)}` : ""}`
          + `<br>${Math.round(100 * sh)}% of the ${rare} stars with the rarer of the two detected`
          + `<br><span class="muted">Both with a record toward ${plural(recorded, "star")}; ${sp(a.k).html} detected toward ${a.d.size}, ${sp(b.k).html} toward ${b.d.size}</span>`;
        const f = share ? sh : list.length / max;
        return `<td class="mx co" ${list.length ? `style="background:color-mix(in srgb, var(--accent) ${Math.round(10 + f * 65)}%, transparent)${f > 0.55 ? ";color:#fff" : ""}"` : ""} data-tip="${esc(tip)}">${list.length ? (share ? `${Math.round(100 * sh)}<span class="co-pct">%</span>` : list.length) : `<span class="dash">·</span>`}</td>`;
      }).join("");
      return `<tr><th scope="row"><a href="#/molecule/${encodeURIComponent(a.k)}">${sp(a.k).html}</a></th>${cells}</tr>`;
    }).join("");
    return `<table class="matrix co-grid"><thead><tr><th></th>${species.map(({ k }) => `<th><a href="#/molecule/${encodeURIComponent(k)}">${sp(k).html}</a></th>`).join("")}</tr></thead><tbody>${rows}</tbody></table>`;
  }

  // Chemistry by class: per class, the parent species detected toward any of its stars, by family and by size (atoms,
  // ions). Presence only. `mode` "species": distinct parent species; "stars": the share of the class's stars with a
  // detection that have one in the column. An inventory reflects how much a class was searched, so the stars and
  // papers behind each row are given.
  const SIZE_COLS = [
    { k: "a2", label: "2 atoms", test: (m) => m.n_atoms === 2 },
    { k: "a3", label: "3 atoms", test: (m) => m.n_atoms === 3 },
    { k: "a4", label: "4–6 atoms", test: (m) => m.n_atoms >= 4 && m.n_atoms <= 6 },
    { k: "a7", label: "7+ atoms, PAHs", test: (m) => m.n_atoms >= 7 || !!m.molecular_class },
    { k: "ion", label: "Ions", test: (m) => !!m.charge },
  ];
  function classChemistryHTML(stars, mode = "species", emission = "any") {
    const counted = stars.filter(inClassStats);
    const parentOf = (k) => A.species[sp(k).parent] || sp(k);
    const det = new Map();  // star -> Set(parent species detected)
    for (const r of A.records) {
      if (r.status !== "detected" || !chemistry.emissionMatches(r, emission)) continue;
      (det.get(r.star) || det.set(r.star, new Set()).get(r.star)).add(parentOf(r.species).key);
    }
    const cols = [...FAMILIES.map((f) => ({ k: f, label: f, test: (m) => m.family === f, fam: true })), ...SIZE_COLS];
    const types = [...new Set(counted.map((s) => s.type))];
    const rows = types.map((t) => {
      const list = counted.filter((s) => s.type === t), withDet = list.filter((s) => det.get(s.id)?.size);
      const all = new Set(withDet.flatMap((s) => [...det.get(s.id)]));
      const papers = new Set(A.records.filter((r) => list.some((s) => s.id === r.star)).map((r) => r.bibcode)).size;
      return { t, list, withDet, all, papers };
    }).filter((r) => r.withDet.length).sort((a, b) => b.withDet.length - a.withDet.length || a.t.localeCompare(b.t));
    const names = (keys) => keys.slice(0, 14).map((k) => sp(k).html).join(", ") + (keys.length > 14 ? `, and ${keys.length - 14} more` : "");
    const shade = (f) => f ? `style="background:color-mix(in srgb, var(--accent) ${Math.round(10 + f * 65)}%, transparent)${f > 0.55 ? ";color:#fff" : ""}"` : "";
    const body = rows.map(({ t, list, withDet, all, papers }) => {
      const cells = cols.map((c, i) => {
        const keys = [...all].filter((k) => c.test(sp(k))).sort();
        const nStars = withDet.filter((s) => [...det.get(s.id)].some((k) => c.test(sp(k)))).length;
        const v = mode === "stars" ? nStars / withDet.length : keys.length / all.size;
        const tip = `<b>${esc(t)}</b> · ${esc(c.label)}<br>${plural(keys.length, "parent species")} detected${keys.length ? `: ${names(keys)}` : ""}<br>${nStars} of ${plural(withDet.length, "star")} with a detection have one`;
        const text = mode === "stars" ? (nStars ? `${Math.round(100 * v)}<span class="co-pct">%</span>` : "") : keys.length || "";
        return `<td class="mx sg${i === FAMILIES.length ? " cc-split" : ""}" ${shade(v)} data-tip="${esc(tip)}">${text || `<span class="dash">·</span>`}</td>`;
      }).join("");
      return `<tr><th scope="row">${esc(t)}<div class="small muted" style="font-weight:400">${withDet.length} of ${plural(list.length, "star")} · ${plural(papers, "paper")}</div></th><td class="mx sg-n">${all.size}</td>${cells}</tr>`;
    }).join("");
    return `<table class="matrix sg-grid cc-grid"><thead><tr><th></th><th title="Distinct parent species detected toward any star of the class">Species</th>${cols.map((c, i) =>
      `<th class="${i === FAMILIES.length ? "cc-split" : ""}">${c.fam ? `<span class="fam-swatch" style="background:${famVar(c.k)}"></span> ` : ""}${esc(c.label.replace(/-bearing$/, ""))}</th>`).join("")}</tr></thead><tbody>${body}</tbody></table>`;
  }

  // Telescopes over time, by wavelength domain: papers per publication year that used each telescope in each domain.
  // A search naming one telescope is placed by its band (read by build_site.py); a search naming several, or with no
  // band, and records from papers extracted before searches were recorded, take each telescope's usual domain.
  const DOMAINS = [
    { id: "optical", label: "Optical / UV", range: "below 0.9 µm", lo: 333000, hi: Infinity, cycles: 9 },
    { id: "nir", label: "Near-IR", range: "0.9–3 µm", lo: 100000, hi: 333000, cycles: 7 },
    { id: "mir", label: "Mid-IR", range: "3–30 µm", lo: 10000, hi: 100000, cycles: 5 },
    { id: "fir", label: "Far-IR", range: "30–300 µm", lo: 1000, hi: 10000, cycles: 3.5 },
    { id: "submm", label: "Sub-mm", range: "0.3–1 mm", lo: 300, hi: 1000, cycles: 2.5 },
    { id: "mm", label: "Millimetre", range: "1–4 mm", lo: 70, hi: 300, cycles: 1.5 },
    { id: "radio", label: "Radio", range: "above 4 mm", lo: 0, hi: 70, cycles: 0.75 },
  ];
  // a wave whose wavelength shortens from radio to optical, drawn at (x, y) in a w × h box
  const waveIcon = (x, y, w, h, cycles) => {
    const pts = [];
    for (let i = 0; i <= 64; i++) pts.push(`${(x + (i / 64) * w).toFixed(1)},${(y + h / 2 - (h / 2) * Math.sin((i / 64) * cycles * 2 * Math.PI)).toFixed(1)}`);
    return `<polyline class="tl-wave" points="${pts.join(" ")}"/>`;
  };
  function telescopesSVG() {
    const home = A.telescope_domains || {};
    const used = new Map();  // "domain|telescope" -> year -> Set(bibcode)
    const add = (dom, t, p) => {
      if (!dom) return;
      const key = `${dom}|${t}`, m = used.get(key) || new Map(), s = m.get(+p.year) || new Set();
      s.add(p.bibcode); m.set(+p.year, s); used.set(key, m);
    };
    // a range counts in a domain when it covers at least 5% of the domain's log width, so a spectrum ending at
    // 9200 Å is not near-IR; a single frequency counts where it falls
    const lg = (v) => Math.log10(Math.min(Math.max(v, 0.1), 3e6));
    const domainsOf = (ghz) => DOMAINS.filter((d) => (ghz || []).some(([a, b]) => a === b ? a >= d.lo && a < d.hi
      : lg(Math.min(b, d.hi)) - lg(Math.max(a, d.lo)) >= 0.05 * (lg(d.hi) - lg(d.lo)))).map((d) => d.id);
    for (const p of A.papers) for (const [sid, b] of Object.entries(p.by_star || {})) {
      if (b.status !== "done") continue;
      if (b.has_coverage) {
        for (const o of b.observations || []) {
          const ts = o.telescopes || [], ds = ts.length === 1 ? domainsOf(o.ghz) : [];
          for (const t of ts) for (const d of ds.length ? ds : [home[t]]) add(d, t, p);
        }
      } else {
        for (const r of A.records) if (r.bibcode === p.bibcode && r.star === sid) for (const t of r.telescopes || []) add(home[t], t, p);
      }
    }
    const total = (m) => new Set([...m.values()].flatMap((s) => [...s])).size;
    const groups = DOMAINS.map((d) => {
      let rows = [...used].filter(([k]) => k.startsWith(`${d.id}|`)).map(([k, m]) => ({ t: k.slice(d.id.length + 1), m, n: total(m), y: Math.min(...m.keys()) }));
      const all = new Map();
      for (const r of rows) for (const [yr, s] of r.m) all.set(yr, new Set([...(all.get(yr) || []), ...s]));
      const rest = rows.filter((r) => r.n < 2);
      rows = rows.filter((r) => r.n >= 2).sort((a, b) => a.y - b.y || b.n - a.n || a.t.localeCompare(b.t));
      if (rest.length === 1) rows.push(rest[0]);
      else if (rest.length) {
        const m = new Map();
        for (const r of rest) for (const [yr, s] of r.m) m.set(yr, new Set([...(m.get(yr) || []), ...s]));
        rows.push({ t: `${rest.length} others`, m, n: total(m), y: Math.min(...m.keys()), others: rest.map((r) => r.t) });
      }
      return { d, rows, n: total(all) };
    }).filter((g) => g.rows.length);
    const years = timelineYears();
    const y0 = years[0].year, y1 = years[years.length - 1].year;
    const rowH = 20, headH = 30, L = 150, R = 40, T = 24, B = 54, W = 920;
    const H = T + groups.reduce((h, g) => h + headH + g.rows.length * rowH, 0) + B;
    const colW = (W - L - R) / (y1 - y0 + 1);
    const x = (yr) => L + (yr - y0) * colW;
    const max = Math.max(...groups.flatMap((g) => g.rows.flatMap((r) => [...r.m.values()].map((s) => s.size))));
    const bottom = H - B;
    let g = "";
    for (const yr of years) if (yr.open) g += `<rect class="fr-open" x="${x(yr.year)}" y="${T}" width="${colW}" height="${bottom - T}"><title>${yr.year}: ${esc(yr.open)}</title></rect>`;
    // the chart is tall: years above and below
    for (let yr = Math.ceil(y0 / 5) * 5; yr <= y1; yr += 5) g += `<line class="gridline" x1="${x(yr) + colW / 2}" x2="${x(yr) + colW / 2}" y1="${T}" y2="${bottom}"/><text class="axis-label" x="${x(yr) + colW / 2}" y="${bottom + 18}" text-anchor="middle">${yr}</text><text class="axis-label" x="${x(yr) + colW / 2}" y="${T - 8}" text-anchor="middle">${yr}</text>`;
    // key: the shade of a cell by papers in its year
    const keyN = [...new Set([1, Math.round(max / 3), Math.round((2 * max) / 3), max])].filter((n) => n >= 1);
    g += `<text class="axis-label" x="${L}" y="${bottom + 42}" text-anchor="end">Papers in the year</text>` + keyN.map((n, i) =>
      `<rect class="tl-cell" x="${L + 10 + i * 46}" y="${bottom + 31}" width="${colW > 10 ? colW - 2 : 12}" height="${rowH - 4}" rx="2" style="fill-opacity:${(0.25 + 0.75 * n / max).toFixed(2)}"/><text class="axis-label" x="${L + 10 + i * 46 + (colW > 10 ? colW - 2 : 12) + 5}" y="${bottom + 43}">${n}</text>`).join("");
    let y = T;
    for (const { d, rows, n } of groups) {
      g += `<line class="tl-sep" x1="0" x2="${W}" y1="${y + 0.5}" y2="${y + 0.5}"/>`;
      g += waveIcon(4, y + 11, 26, 10, d.cycles);
      g += `<text class="tl-domain" x="38" y="${y + 20}">${esc(d.label)} <tspan class="tl-range">${esc(d.range)}</tspan></text>`;
      g += `<text class="axis-label" x="${W - R + 6}" y="${y + 20}" font-weight="600">${n}</text>`;
      y += headH;
      for (const r of rows) {
        g += `<text class="tl-name" x="${L - 8}" y="${y + rowH / 2 + 4}" text-anchor="end">${esc(r.t)}${r.others ? `<title>${esc(r.others.join(", "))}</title>` : ""}</text>`;
        g += `<text class="axis-label" x="${W - R + 6}" y="${y + rowH / 2 + 4}">${r.n}</text>`;
        for (const [yr, s] of [...r.m].sort((a, b) => a[0] - b[0])) {
          const f = s.size / max, list = [...s].map((b) => esc(paperOf[b]?.label || b));
          const tip = `<b>${esc(r.t)}</b> · ${esc(d.label)} · ${yr}<br>${plural(s.size, "paper")}: ${list.slice(0, 8).join(", ")}${list.length > 8 ? `, and ${list.length - 8} more` : ""}${r.others ? `<br><span class="muted">${esc(r.others.join(", "))}</span>` : ""}`;
          g += `<rect class="tl-cell" data-tip="${esc(tip)}" x="${x(yr) + 1}" y="${y + 2}" width="${colW - 2}" height="${rowH - 4}" rx="2" style="fill-opacity:${(0.25 + 0.75 * f).toFixed(2)}"/>`;
        }
        y += rowH;
      }
    }
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Papers per year that used each telescope, grouped by wavelength domain">${g}</svg>`;
  }

  function attentionSVG(stars) {
    const pts = stars.map((s) => {
      const recs = A.records.filter((r) => r.star === s.id);
      return { s, x: new Set(recs.map((r) => r.bibcode)).size, y: aggregate(recs).filter((a) => a.status === "detected").length };
    }).filter((p) => p.x > 0);
    const W = 720, H = 360, L = 48, R = 16, T = 14, B = 44;
    // y on log(1 + n): most stars have one to three species, a few have tens; x on log n: most stars have one to
    // three papers, a few have a hundred
    const LOG_TICKS = [1, 2, 5, 10, 20, 50, 100, 200, 500];
    const xMax = Math.max(...pts.map((p) => p.x)), yMax = Math.max(...pts.map((p) => p.y));
    const xt = LOG_TICKS.filter((v, i, a) => v <= xMax || a[i - 1] < xMax);
    const yt = [0, ...LOG_TICKS].filter((v, i, a) => v <= yMax || a[i - 1] < yMax);
    const ym = Math.log1p(yt[yt.length - 1]), xl = Math.log10(xt[xt.length - 1]);
    const PAD = 14;  // room for the dots at one paper
    const X = (v) => L + PAD + (Math.log10(v) / xl) * (W - L - R - PAD), Y = (v) => H - B - (Math.log1p(v) / ym) * (H - T - B);
    let g = "";
    g += yt.map((v) => `<line class="gridline" x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}"/><text class="axis-label" x="${L - 8}" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
    g += xt.map((v) => `<line class="gridline" x1="${X(v)}" x2="${X(v)}" y1="${T}" y2="${Y(0)}"/><text class="axis-label" x="${X(v)}" y="${H - B + 26}" text-anchor="middle">${v}</text>`).join("");
    g += `<line class="axis" x1="${L}" x2="${W - R}" y1="${Y(0)}" y2="${Y(0)}"/>`;
    const groups = new Map();
    for (const p of pts) { const k = `${p.x},${p.y}`; (groups.get(k) || groups.set(k, []).get(k)).push(p); }
    let dots = "", labels = "";
    const placed = yt.map((v) => [L - 34, Y(v) - 10, L, Y(v) + 4]);  // keep labels off the tick labels
    for (const list of [...groups.values()].sort((a, b) => b.length - a.length)) {
      const { x, y } = list[0], cx = X(x), cy = Y(y);
      const tip = list.length === 1 ? `<b>${esc(list[0].s.name)}</b><br>${esc(list[0].s.type)}<br>${plural(y, "species")} detected · ${plural(x, "paper")}`
        : `<b>${list.length} stars</b> · ${plural(y, "species")} detected · ${plural(x, "paper")}<br>${list.map((p) => esc(p.s.name)).join(", ")}`;
      if (list.length === 1) {
        const s = list[0].s;
        dots += `<a href="#/star/${s.id}" data-tip="${esc(tip)}"><circle class="at-dot" cx="${cx}" cy="${cy}" r="6" style="fill:${starColor(s)}"/><circle class="hit" cx="${cx}" cy="${cy}" r="11"/></a>`;
        if (y >= 7) labels += placeLabel(placed, cx, cy, 6, s.name, "sky-label at-label", [L, T, W - R, H - B]);
      } else {
        const r = 5 + 1.1 * Math.sqrt(list.length - 1);
        dots += `<g data-tip="${esc(tip)}"><circle class="at-group" cx="${cx}" cy="${cy}" r="${r.toFixed(1)}"/><text class="at-n" x="${cx}" y="${cy + 4}" text-anchor="middle">${list.length}</text><circle class="hit" cx="${cx}" cy="${cy}" r="${Math.max(r, 11)}"/></g>`;
      }
    }
    g += `<text class="axis-title" x="${(L + W - R) / 2}" y="${H - 6}" text-anchor="middle">Papers in the atlas with a record of the star (log scale)</text>`;
    g += `<text class="axis-title" transform="translate(13,${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">Species detected (log scale)</text>`;
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Species detected against papers, one dot per star">${g}${dots}${labels}</svg>`;
  }

  // Positions use cited stellar parameters; chemistry is presence/status only.
  function chemistryHrSVG(rows, overlay, labels, context = true) {
    if (!rows.length) return `<div class="empty">No stars in this class have both plotted parameters.</div>`;
    const W = 920, H = 480, L = 62, R = 28, T = 26, B = 48;
    const temperatures = rows.map((r) => Math.log10(r.params.te.numeric));
    const luminosities = rows.map((r) => r.params.lu.numeric);
    const tlo = Math.floor((Math.min(...temperatures) - 0.08) * 10) / 10;
    const thi = Math.ceil((Math.max(...temperatures) + 0.08) * 10) / 10;
    const llo = Math.floor((Math.min(...luminosities) - 0.2) * 2) / 2;
    const lhi = Math.ceil((Math.max(...luminosities) + 0.2) * 2) / 2;
    const x = (v) => L + (thi - v) / (thi - tlo) * (W - L - R);
    const y = (v) => T + (lhi - v) / (lhi - llo) * (H - T - B);
    const xt = [2000, 3000, 4000, 6000, 8000, 10000, 20000, 30000, 40000, 60000, 100000].filter((v) => Math.log10(v) >= tlo && Math.log10(v) <= thi);
    const yt = Array.from({ length: Math.round((lhi - llo) * 2) + 1 }, (_, i) => llo + i / 2);
    let g = xt.map((v) => `<line class="gridline" x1="${x(Math.log10(v))}" x2="${x(Math.log10(v))}" y1="${T}" y2="${H - B}"/><text class="axis-label" x="${x(Math.log10(v))}" y="${H - B + 20}" text-anchor="middle">${v.toLocaleString("en-US")}</text>`).join("");
    g += yt.map((v) => `<line class="gridline" x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}"/><text class="axis-label" x="${L - 10}" y="${y(v) + 4}" text-anchor="end">${v.toFixed(1)}</text>`).join("");
    if (context) {
      // schematic regions as on the star pages (Humphreys & Davidson 1994, Wolf 1989, de Jager 1998), and lines of
      // constant radius: log L/L☉ = 2 log R/R☉ + 4 log (T_eff / 5772 K)
      const P = (arr) => arr.map(([a, b]) => `${x(a).toFixed(1)},${y(b).toFixed(1)}`).join(" ");
      let c = `<polygon class="region" points="${P([[4.18, 5.25], [4.30, 5.25], [4.64, 6.62], [4.52, 6.62]])}"/>`;
      // along the strip, read from its luminous, hot end
      c += `<text class="region-label" transform="translate(${x(4.5)},${y(6.25)}) rotate(${(Math.atan2(y(5.25) - y(6.62), x(4.30) - x(4.64)) * 180 / Math.PI).toFixed(1)})">S Dor strip</text>`;
      c += `<rect class="region void" x="${x(4.0)}" y="${T}" width="${x(3.86) - x(4.0)}" height="${y(5.6) - T}"/>`;
      c += `<text class="region-label" x="${x(3.93)}" y="${T + 14}" text-anchor="middle">Yellow Void</text>`;
      c += `<rect class="region" x="${x(3.64)}" y="${y(5.75)}" width="${x(3.5) - x(3.64)}" height="${y(4.5) - y(5.75)}" rx="8"/>`;
      c += `<text class="region-label" x="${x(3.57)}" y="${y(4.5) + 14}" text-anchor="middle">RSGs</text>`;
      const hd = (lt) => (lt >= 4.05 ? 5.8 + (lt - 4.05) * (6.72 - 5.8) / (4.75 - 4.05) : 5.8);
      c += `<polyline class="hd-limit" points="${P([[thi, hd(thi)], [4.05, 5.8], [tlo, 5.8]])}"/>`;
      c += `<text class="region-label" x="${x(3.62)}" y="${y(5.8) - 6}">H–D limit</text>`;
      for (const r of [10, 100, 1000]) {
        const ll = (lt) => 2 * Math.log10(r) + 4 * (lt - Math.log10(5772));
        c += `<line class="iso-r" x1="${x(thi)}" y1="${y(ll(thi))}" x2="${x(tlo)}" y2="${y(ll(tlo))}"/>`;
        // the label where the line leaves the plot through the top or the left
        const lt = Math.min(thi, (lhi - 0.15 - 2 * Math.log10(r)) / 4 + Math.log10(5772));
        if (ll(lt) > llo) c += `<text class="region-label iso-r-label" x="${x(lt) + 4}" y="${y(ll(lt)) + 12}">${r.toLocaleString("en-US")} R☉</text>`;
      }
      g += `<defs><clipPath id="hr-atlas-clip"><rect x="${L}" y="${T}" width="${W - L - R}" height="${H - T - B}"/></clipPath></defs><g class="hr-context" clip-path="url(#hr-atlas-clip)">${c}</g>`;
    }
    g += `<text class="axis-title" x="${(L + W - R) / 2}" y="${H - 4}" text-anchor="middle">Effective temperature (K) · hotter → cooler</text><text class="axis-title" transform="translate(16,${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">log L/L☉</text>`;
    const sourceText = (p) => `${paperOf[p.bibcode]?.label || p.bibcode || "Source not recorded"}${p.cited ? `, citing ${p.cited}` : ""}`;
    const labelBoxes = [];
    const points = rows.map((r) => [x(Math.log10(r.params.te.numeric)), y(r.params.lu.numeric)]);
    const nameLabel = (s, cx, cy) => {
      if (!labels) return "";
      const width = s.name.length * 6.4;
      const sides = cx > (L + W - R) / 2 ? [-1, 1] : [1, -1];
      for (let step = 0; step < 4; step++) for (const side of sides) for (const sign of [-1, 1]) {
        const ly = cy + sign * (12 + step * 16), lx = cx + side * 10;
        const box = [side < 0 ? lx - width : lx, ly - 11, side < 0 ? lx : lx + width, ly + 3];
        if (box[0] < L || box[2] > W - R || box[1] < T || box[3] > H - B) continue;
        if (labelBoxes.some((b) => box[0] < b[2] + 4 && box[2] + 4 > b[0] && box[1] < b[3] + 4 && box[3] + 4 > b[1])) continue;
        if (points.some(([px, py]) => px > box[0] - 5 && px < box[2] + 5 && py > box[1] - 5 && py < box[3] + 5)) continue;
        labelBoxes.push(box);
        return `${step ? `<line class="hr-label-lead" x1="${cx}" y1="${cy}" x2="${lx}" y2="${ly - 4}"/>` : ""}<text class="hr-atlas-label" x="${lx}" y="${ly}" text-anchor="${side < 0 ? "end" : "start"}">${esc(s.name)}</text>`;
      }
      return "";
    };
    // Missing records are drawn first so reported statuses remain selectable in crowded regions.
    const ordered = [...rows].sort((a, b) => (a.status !== null) - (b.status !== null));
    // names go first to the stars with a record (in overlay mode), then to the richer inventories
    const named = new Map();
    for (const r of [...rows].sort((a, b) => (b.status !== null) - (a.status !== null) || (b.n || 0) - (a.n || 0))) {
      named.set(r.s.id, nameLabel(r.s, x(Math.log10(r.params.te.numeric)), y(r.params.lu.numeric)));
    }
    g += ordered.map(({ s, params, status }) => {
      const cx = x(Math.log10(params.te.numeric)), cy = y(params.lu.numeric);
      const label = overlay ? (status ? STATUS_SHORT[status] : "No record") : s.type;
      const tip = `<b>${esc(s.name)}</b> · ${esc(label)}<br>T<sub>eff</sub>: ${params.te.numeric.toLocaleString("en-US")} K · ${esc(sourceText(params.te))}<br>log L/L☉: ${params.lu.numeric.toFixed(2)} · ${esc(sourceText(params.lu))}`;
      const mark = overlay && status === "not_detected"
        ? `<path class="hr-status not_detected" d="M${cx - 5},${cy - 5}l10,10m-10,0l10,-10"/>`
        : `<circle class="hr-status ${overlay ? status || "no-record" : "stellar"}" cx="${cx}" cy="${cy}" r="5.5"${overlay ? "" : ` style="fill:${tempColor(params.te.numeric)}"`}/>`;
      return `<a href="#/star/${encodeURIComponent(s.id)}" data-star="${esc(s.id)}" data-status="${status || "no_record"}" data-tip="${esc(tip)}" aria-label="${esc(`${s.name}: ${label}. Open inventory.`)}"><title>${esc(`${s.name} · ${label}\nT_eff ${params.te.numeric} K · ${sourceText(params.te)}\nlog L/L☉ ${params.lu.numeric} · ${sourceText(params.lu)}`)}</title>${mark}${named.get(s.id)}</a>`;
    }).join("");
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="HR diagram of stars with cited parameters and molecular status"><title>Stellar luminosity versus effective temperature. Select a star to open its inventory.</title>${g}</svg>`;
  }

  function wireChemistryHr(stars) {
    const P = route.params;
    const overlays = ["", ...Object.keys(A.species).map((k) => `species:${k}`), ...FAMILIES.map((f) => `family:${f}`)];
    const state = {
      overlay: overlays.includes(P.get("hr")) ? P.get("hr") : "",
      emission: ["any", "thermal", "maser"].includes(P.get("hr-emission")) ? P.get("hr-emission") : "any",
      cls: stars.some((s) => s.type === P.get("hr-class")) ? P.get("hr-class") : "",
      labels: P.get("hr-labels") === "1",
      context: P.get("hr-context") !== "0",
    };
    const sourceHTML = (p) => `<a href="https://ui.adsabs.harvard.edu/abs/${encodeURIComponent(p.bibcode)}" target="_blank" rel="noopener">${esc(paperOf[p.bibcode]?.label || p.bibcode)} ↗</a>${p.cited ? `<span class="muted"> · citing ${esc(p.cited)}</span>` : ""}${paramOk(p) ? "" : ` <span class="badge warn">Check number</span>`}`;
    const records = new Map(stars.map((s) => [s.id, A.records.filter((r) => r.star === s.id)]));
    const render = () => {
      document.getElementById("hr-overlay").value = state.overlay;
      document.getElementById("hr-emission").value = state.emission;
      document.getElementById("hr-emission").disabled = !state.overlay;
      document.getElementById("hr-class").value = state.cls;
      document.getElementById("hr-labels").checked = state.labels;
      document.getElementById("hr-context").checked = state.context;
      const selected = stars.filter((s) => !state.cls || s.type === state.cls);
      const keys = state.overlay.startsWith("species:") ? [state.overlay.slice(8)] : Object.values(A.species).filter((m) => `family:${m.family}` === state.overlay).map((m) => m.key);
      const rows = selected.map((s) => ({ s, params: chemistry.hrParameters(s), status: chemistry.bestStatus(records.get(s.id), keys, state.emission),
        n: aggregate(records.get(s.id)).filter((a) => a.status === "detected").length }));
      const placed = rows.filter((r) => r.params), missing = rows.filter((r) => !r.params);
      const chart = document.getElementById("vz-hr");
      chart.innerHTML = chemistryHrSVG(placed, state.overlay, state.labels, state.context);
      wireTooltips(chart);
      document.getElementById("hr-count").textContent = `${placed.length} of ${selected.length} stars plotted`;
      document.getElementById("hr-legend").innerHTML = state.overlay ? ["detected", "tentative", "not_detected"].map((st) => `<span>${glyph(st)}${STATUS_SHORT[st]} (${placed.filter((r) => r.status === st).length})</span>`).join("") + `<span><span class="glyph observed"></span>No record (${placed.filter((r) => r.status === null).length})</span>` : `<span>Colour follows effective temperature. Each point is one star.</span>`;
      document.getElementById("hr-sources").innerHTML = `<details><summary>Parameter sources (${placed.length} stars)</summary><div class="table-wrap"><table><thead><tr><th>Star</th><th>T<sub>eff</sub> (K) · source</th><th>log L/L☉ · source</th>${state.overlay ? "<th>Molecular status</th>" : ""}</tr></thead><tbody>${placed.map(({ s, params, status }) => `<tr><td><a href="#/star/${encodeURIComponent(s.id)}">${esc(s.name)}</a></td><td><b>${params.te.numeric.toLocaleString("en-US")}</b><div class="small">${sourceHTML(params.te)}</div><div class="small muted">As reported: ${esc(params.te.value)} ${esc(params.te.unit)}</div></td><td><b>${params.lu.numeric.toFixed(2)}</b><div class="small">${sourceHTML(params.lu)}</div><div class="small muted">As reported: ${esc(params.lu.value)} ${esc(params.lu.unit)}</div></td>${state.overlay ? `<td>${status ? `${glyph(status)} ${STATUS_SHORT[status]}` : "No record"}</td>` : ""}</tr>`).join("")}</tbody></table></div></details>${missing.length ? `<details style="margin-top:10px"><summary>${missing.length} stars without both plotted parameters</summary><p class="small muted">A position needs a positive temperature and a finite luminosity; upper and lower limits are not plotted as point estimates.</p><div class="hr-missing small">${missing.map(({ s }) => `<a href="#/star/${encodeURIComponent(s.id)}">${esc(s.name)}</a>`).join(" · ")}</div></details>` : ""}`;
    };
    const update = () => {
      const q = new URLSearchParams(route.params);
      for (const [k, v] of [["hr", state.overlay], ["hr-emission", state.emission === "any" ? "" : state.emission], ["hr-class", state.cls], ["hr-labels", state.labels ? "1" : ""], ["hr-context", state.context ? "" : "0"]]) {
        if (v) q.set(k, v); else q.delete(k);
      }
      route.params = q;
      history.replaceState(null, "", `#/visualizations${q.size ? "?" + q : ""}`);
      render();
    };
    for (const [id, key] of [["hr-overlay", "overlay"], ["hr-emission", "emission"], ["hr-class", "cls"]]) document.getElementById(id).addEventListener("change", (e) => { state[key] = e.target.value; update(); });
    document.getElementById("hr-labels").addEventListener("change", (e) => { state.labels = e.target.checked; update(); });
    document.getElementById("hr-context").addEventListener("change", (e) => { state.context = e.target.checked; update(); });
    render();
  }

  function viewViz() {
    const curated = A.stars.filter((s) => s.status === "curated");
    const types = [...new Set(curated.map((s) => s.type))].sort();
    const state = { type: "", iso: false, all: false, molType: "", molSort: "detected", molEm: "any", frType: "", frIso: false, sotIso: false, sotType: "", sotEm: "any", coType: "", coIso: false, coEm: "any", coShare: false };
    const classOptions = `<option value="">All (${curated.length})</option>${types.map((t) => `<option value="${esc(t)}">${esc(t)} (${curated.filter((s) => s.type === t).length})</option>`).join("")}`;
    const ofType = (t) => curated.filter((s) => !t || s.type === t);
    const ifOpen = (text) => (papersPerYearData().some((r) => r.open) ? text : "");  // notes on open years, only while there are any
    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Visualizations</div>
      <h1>Visualizations</h1>
      <p class="lede" style="margin:10px 0 8px">Summary graphics of the inventories: where the stars are, which molecules are seen around them, where and how much each star has been observed, and how far the records can be trusted. They count records and show presence; values from different papers are never placed on a shared axis.</p>
      <nav class="toc small">${[["vz-s-map", "Sky"], ["chemistry-hr", "HR diagram"], ["vz-s-status", "Detected / not / no record"], ["vz-s-searched", "Searches"], ["vz-s-cc", "By class"], ["vz-s-first", "First records"], ["vz-s-sot", "Species over time"], ["vz-s-co", "Seen together"], ["vz-s-tl", "Telescopes"], ["vz-s-att", "Attention"], ["vz-s-ppy", "Papers per year"], ["vz-trust-section", "Trust"]].map(([id, l]) => `<a href="#/visualizations" data-jump="${id}">${l}</a>`).join("")}</nav>

      <section id="vz-s-map">
        <div class="toolbar"><h2 style="margin:0">Where the stars are</h2>
          <label class="small">Class <select id="vz-type" class="cx-input cx-small"><option value="">All (${curated.length})</option>${types.map((t) => `<option value="${esc(t)}">${esc(t)} (${curated.filter((s) => s.type === t).length})</option>`).join("")}</select></label></div>
        <div class="card pad sky-card"><div class="chart sky" id="vz-map"></div>
          <p class="small muted" id="vz-map-note" style="margin:6px 0 0"></p></div>
      </section>

      <section id="chemistry-hr">
        <div class="toolbar"><h2 style="margin:0">Chemistry across the HR diagram</h2><span class="small muted" id="hr-count" aria-live="polite"></span></div>
        <p class="small muted">Choose a molecule or family to see its best reported status for each star. Select a point to open its inventory. “No record” means there is no record for that selection and emission type; it does not imply a non-detection.</p>
        <div class="cx-controls hr-controls">
          <label class="small">Highlight <select class="cx-input" id="hr-overlay"><option value="">Stellar temperature</option><optgroup label="Molecules">${speciesOptions("", "species:")}</optgroup><optgroup label="Families">${FAMILIES.map((f) => `<option value="family:${esc(f)}">${esc(f)}</option>`).join("")}</optgroup></select></label>
          <label class="small">Emission <select class="cx-input cx-small" id="hr-emission">${emissionOptions("any")}</select></label>
          <label class="small">Class <select class="cx-input cx-small" id="hr-class"><option value="">All</option>${types.map((t) => `<option value="${esc(t)}">${esc(t)}</option>`).join("")}</select></label>
          <label class="cx-toggle"><input type="checkbox" id="hr-labels"> Show names where space allows</label>
          <label class="cx-toggle" title="Schematic regions after Humphreys &amp; Davidson (1994), Wolf (1989) and de Jager (1998), and lines of constant radius"><input type="checkbox" id="hr-context"> H–D limit, regions and radii</label>
        </div>
        <div class="card pad"><div class="chart hr-atlas" id="vz-hr"></div><div class="cx-legend small legend-accent" id="hr-legend"></div></div>
        <p class="small muted">Each position uses one cited numeric value per stellar parameter, from the same paper where available. Values from different papers are not averaged. Molecular quantities are not plotted. A family takes the best status of any of its species, including isotopologues.</p>
        <div id="hr-sources" class="hr-sources"></div>
      </section>

      <section id="vz-s-status">
        <div class="toolbar"><h2 style="margin:0">Detected, not detected, no record</h2>
          <label class="small">Class <select id="vz-mol-type" class="cx-input cx-small">${classOptions}</select></label>
          <label class="small">Order <select id="vz-mol-sort" class="cx-input cx-small"><option value="detected">Most detected</option><option value="recorded">Most records</option></select></label>
          <label class="small">Emission <select id="vz-mol-em" class="cx-input cx-small">${emissionOptions("any")}</select></label>
          <label class="cx-toggle small"><input type="checkbox" id="vz-iso"> Isotopologues</label></div>
        <p class="small muted" style="margin:-4px 0 12px">Each bar is every star in the selection, by the best status any paper reports for it: <span class="mb-key detected"></span> detected, <span class="mb-key tentative"></span> tentative only, <span class="mb-key not_detected"></span> non-detections only, <span class="mb-key cov-none"></span> no record (not searched, or searched and not reported). The number is stars with a detection, out of stars with any record. Papers seldom report non-detections of rare species, so a full bar of records is not a detection rate. Thermal or maser keeps the records with lines of that kind (SiO, H<sub>2</sub>O and OH are mostly maser surveys); a record with both counts for either.</p>
        <div class="card pad" id="vz-mols"></div>
      </section>

      <section id="vz-s-searched">
        <div class="toolbar"><h2 style="margin:0">Where the stars have been searched</h2></div>
        <p class="small muted" style="margin:-4px 0 12px">Searches, not results: each paper lists where it looked (facility and spectral coverage), and a search counts in every band its coverage falls in. Per class, stars with a search in the band; the second column is stars with any search whose band could be read, out of stars in the class. Papers extracted before searches were recorded (2026-09-30) add none. Where the coverage names lines but no frequency, the band is read from the line names, and failing that from the facility or band name; the tooltips say so.</p>
        <div class="card pad"><div class="chart cs" id="vz-cs">${coverageSpectrumSVG(curated.filter(inClassStats))}</div>
          <p class="small muted" style="margin:6px 0 0"><span class="cs-scale" aria-hidden="true"><span>a few</span><span class="cs-ramp"></span><span>all</span></span> Darker: a larger share of the class's searched stars (the count on the left) has a search reaching into that frequency range; a class of one or two stars reaches the darkest shade with a single search. A narrow spectral window fills its whole bin, so this shows where anyone looked, not how much of each range was covered or how deep. Blank is no recorded search.${curated.some((s) => !inClassStats(s)) ? ` Class totals leave out ${curated.filter((s) => !inClassStats(s)).map((s) => esc(s.name)).join(", ")}, whose nature the papers leave in doubt.` : ""}</p></div>
        <div class="card" style="margin-top:12px"><div class="table-wrap" id="vz-sg-summary"></div></div>
        <details class="sg-details"><summary class="small">Per star: papers with a search in each band</summary>
          <div class="card" style="margin-top:10px"><div class="table-wrap" id="vz-sg-stars"></div></div></details>
      </section>

      <section id="vz-s-cc">
        <div class="toolbar"><h2 style="margin:0">Chemistry by class</h2>
          <label class="small">Show <select id="vz-cc-mode" class="cx-input cx-small"><option value="species">Species detected</option><option value="stars">Share of stars</option></select></label>
          <label class="small">Emission <select id="vz-cc-em" class="cx-input cx-small">${emissionOptions("any")}</select></label></div>
        <p class="small muted" style="margin:-4px 0 12px">For each class, the parent species (isotopologues counted with their parent) detected toward any of its stars, by chemical family and by size; <i>Species</i> is all of them. Shading is the share of the class's species in the column, or with <i>Share of stars</i>, the share of the class's stars with a detection that have one in the column. This is what has been reported, so it follows how much each class was searched and in which bands (the stars and papers under each class, and <a href="#/visualizations" data-jump="vz-s-searched">where the stars have been searched</a>): a missing family is not an absence. Classes with no detection are left out.</p>
        <div class="card"><div class="table-wrap" id="vz-cc"></div></div>
      </section>

      <section id="vz-s-first">
        <div class="toolbar"><h2 style="margin:0">First records over time</h2>
          <label class="small">Class <select id="vz-fr-type" class="cx-input cx-small">${classOptions}</select></label>
          <label class="cx-toggle small"><input type="checkbox" id="vz-fr-iso"> Isotopologues</label></div>
        <p class="small muted" style="margin:-4px 0 12px">For each species, the publication year of the first paper in the atlas that reports it toward each star (detected or tentative); dot area grows with the number of stars. <span class="fr-key"></span> detected, <span class="fr-key tentative"></span> tentative only, <span class="fr-key claim"></span> the paper claims the first detection of the species in that object. ${ifOpen("Shaded years are still open in the atlas, so an earlier report may be missing. ")}A first record here is the first in the atlas, not necessarily the first ever. The 18 species seen toward most stars are shown.</p>
        <div class="card pad"><div class="chart fr" id="vz-fr"></div></div>
      </section>

      <section id="vz-s-sot">
        <div class="toolbar"><h2 style="margin:0">Species in the atlas over time</h2>
          <label class="small">Class <select id="vz-sot-type" class="cx-input cx-small">${classOptions}</select></label>
          <label class="small">Emission <select id="vz-sot-em" class="cx-input cx-small">${emissionOptions("any")}</select></label>
          <label class="cx-toggle small"><input type="checkbox" id="vz-sot-iso"> Isotopologues</label></div>
        <p class="small muted" style="margin:-4px 0 12px">The number of distinct species detected toward any star of the selection, by the publication year of the first paper in the atlas that reports a detection. Each dot is a year that added species; its tooltip names them, with the stars, papers and telescopes. This is the first detection in the atlas, not necessarily the first ever: papers outside the search (before 1975, or not about these stars) are not counted. With all classes, either emission and isotopologues, the total matches the count of species detected on the home page. Thermal or maser keeps the records with lines of that kind; a record with both counts for either.</p>
        <div class="card pad"><div class="chart sot" id="vz-sot"></div></div>
      </section>

      <section id="vz-s-co">
        <div class="toolbar"><h2 style="margin:0">Molecules seen together</h2>
          <label class="small">Class <select id="vz-co-type" class="cx-input cx-small">${classOptions}</select></label>
          <label class="small">Emission <select id="vz-co-em" class="cx-input cx-small">${emissionOptions("any")}</select></label>
          <label class="small">Show <select id="vz-co-share" class="cx-input cx-small"><option value="">Stars with both</option><option value="1">Share of the rarer</option></select></label>
          <label class="cx-toggle small"><input type="checkbox" id="vz-co-iso"> Isotopologues</label></div>
        <p class="small muted" style="margin:-4px 0 12px">For each pair of the 16 species detected toward most stars, the stars where both are detected (best status any paper reports); the diagonal is the stars where the species is detected. A dot means no star with both detections, which is not evidence that one excludes the other: most stars were searched for few species. Each tooltip gives the stars where both have a record. <i>Share of the rarer</i> divides the stars with both by the stars with the rarer of the two (100% when every star with the rarer species also has the other), so a pair of rare species that always appear together stands out against pairs of common ones.</p>
        <div class="card"><div class="table-wrap" id="vz-co"></div></div>
      </section>


      <section id="vz-s-tl">
        <h2>Telescopes over time</h2>
        <p class="small muted" style="margin:-4px 0 12px">Papers per publication year that used each telescope, grouped by wavelength domain, from the facilities named by their records and searches; darker cells have more papers, and the numbers at the right are papers in total (bold: the domain). A search naming one telescope is placed by its band, so a telescope can appear in two domains (Herschel: PACS far-IR, SPIRE and HIFI sub-mm); a search naming several telescopes or no band, and papers extracted before searches were recorded, take each telescope's usual domain. A paper counts once per row it uses. Telescopes with a single paper in a domain share its last row.${ifOpen(" Shaded years are still open in the atlas.")}</p>
        <div class="card pad"><div class="chart tl" id="vz-tl"></div></div>
      </section>

      <section id="vz-s-att">
        <h2>Inventory and attention</h2>
        <p class="small muted" style="margin:-4px 0 12px">One dot per star: species detected against the papers in the atlas that report on it. Stars sharing a point are drawn as one grey dot with their number. The richest inventories belong to the most-observed stars, so a short inventory often means few searches rather than poor chemistry.${ifOpen(" Only the years extracted so far are counted.")}</p>
        <div class="card pad"><div class="chart at" id="vz-att">${attentionSVG(curated)}</div></div>
      </section>

      <section id="vz-s-ppy">
        <h2>Papers per year</h2>
        <p class="small muted" style="margin:-4px 0 12px">Included papers by publication year, one year at a time and as a running total. The atlas grows one search year at a time (Method)${ifOpen(", so a hatched bar or hollow point is a year whose screening, human check or extraction is still open, not a year with few papers")}.</p>
        <div class="card pad" id="vz-ppy">${papersPerYearHTML()}</div>
        <p class="small muted" style="margin-top:8px">How these papers were selected, from the ADS search to inclusion: <a href="#/method">Method</a>, Flow of papers.</p>
      </section>

      <section id="vz-trust-section">
        <h2>How far the records can be trusted</h2>
        <p class="small muted" style="margin:-4px 0 12px">What the audit (<a href="#/method">Method</a>, Audit) checked, and against which text. A quote found in the paper shows that the text exists there, not that it was read right; a number not found in its quote needs a look on the page. For scans, the audit checks the OCR text, which misreads subscripts, superscripts and Greek letters; the records of scans OCR'd by the atlas are to be checked on the page. Whether a person has checked a record is not recorded yet.</p>
        <div class="card pad" id="vz-trust">${trustHTML()}</div>
      </section>`;

    const renderMap = () => {
      const list = curated.filter((s) => !state.type || s.type === state.type).map((s) => {
        const det = aggregate(A.records.filter((r) => r.star === s.id)).filter((a) => a.status === "detected");
        return { s, n: det.length, ra: sexa(s.ra, true), dec: sexa(s.dec, false) };
      });
      const located = list.filter((r) => r.ra != null && r.dec != null), missing = list.filter((r) => r.ra == null || r.dec == null);
      const map = document.getElementById("vz-map");
      map.innerHTML = skyMapSVG(located);
      wireTooltips(map);
      document.getElementById("vz-map-note").innerHTML = `${plural(located.length, "star")} with coordinates. Colour as the star icons (from T<sub>eff</sub>); dot area grows with the species detected; the eight richest are named.`
        + (missing.length ? ` ${missing.length} ${missing.length === 1 ? "star has" : "stars have"} no coordinates yet (not resolved in SIMBAD): ${missing.map((r) => esc(r.s.name)).join(", ")}.` : "");
    };
    const renderMols = () => {
      const box = document.getElementById("vz-mols"), m = coverageBarsHTML(ofType(state.molType), state.iso, state.molSort, state.all, state.molEm);
      box.innerHTML = m.html + (m.more || state.all ? `<button class="link-button small" id="vz-more" style="margin-top:10px">${state.all ? "Show the top 20" : `Show all ${m.total}`}</button>` : "");
      wireTooltips(box);
      document.getElementById("vz-more")?.addEventListener("click", () => { state.all = !state.all; renderMols(); });
    };
    document.getElementById("vz-type").addEventListener("change", (e) => { state.type = e.target.value; renderMap(); });
    const renderFr = () => {
      const box = document.getElementById("vz-fr");
      box.innerHTML = firstRecordsSVG(ofType(state.frType), state.frIso);
      wireTooltips(box);
    };
    document.getElementById("vz-iso").addEventListener("change", (e) => { state.iso = e.target.checked; renderMols(); });
    document.getElementById("vz-mol-type").addEventListener("change", (e) => { state.molType = e.target.value; renderMols(); });
    document.getElementById("vz-mol-sort").addEventListener("change", (e) => { state.molSort = e.target.value; renderMols(); });
    document.getElementById("vz-mol-em").addEventListener("change", (e) => { state.molEm = e.target.value; renderMols(); });
    document.getElementById("vz-fr-type").addEventListener("change", (e) => { state.frType = e.target.value; renderFr(); });
    document.getElementById("vz-fr-iso").addEventListener("change", (e) => { state.frIso = e.target.checked; renderFr(); });
    const renderSot = () => {
      const box = document.getElementById("vz-sot");
      box.innerHTML = speciesOverTimeSVG(state.sotIso, state.sotType ? ofType(state.sotType) : null, state.sotEm);
      wireTooltips(box);
    };
    document.getElementById("vz-sot-iso").addEventListener("change", (e) => { state.sotIso = e.target.checked; renderSot(); });
    document.getElementById("vz-sot-type").addEventListener("change", (e) => { state.sotType = e.target.value; renderSot(); });
    document.getElementById("vz-sot-em").addEventListener("change", (e) => { state.sotEm = e.target.value; renderSot(); });
    const sg = searchGridHTML(curated);
    document.getElementById("vz-sg-summary").innerHTML = sg.summary;
    document.getElementById("vz-sg-stars").innerHTML = sg.perStar;
    wireTooltips(document.getElementById("vz-sg-summary"));
    wireTooltips(document.getElementById("vz-sg-stars"));
    const renderCc = () => {
      const box = document.getElementById("vz-cc");
      box.innerHTML = classChemistryHTML(curated, document.getElementById("vz-cc-mode").value, document.getElementById("vz-cc-em").value);
      wireTooltips(box);
    };
    ["vz-cc-mode", "vz-cc-em"].forEach((id) => document.getElementById(id).addEventListener("change", renderCc));
    renderCc();
    const renderCo = () => {
      const box = document.getElementById("vz-co");
      box.innerHTML = cooccurrenceHTML(ofType(state.coType), state.coIso, state.coEm, state.coShare);
      wireTooltips(box);
    };
    document.getElementById("vz-co-type").addEventListener("change", (e) => { state.coType = e.target.value; renderCo(); });
    document.getElementById("vz-co-iso").addEventListener("change", (e) => { state.coIso = e.target.checked; renderCo(); });
    document.getElementById("vz-co-em").addEventListener("change", (e) => { state.coEm = e.target.value; renderCo(); });
    document.getElementById("vz-co-share").addEventListener("change", (e) => { state.coShare = !!e.target.value; renderCo(); });
    document.getElementById("vz-tl").innerHTML = telescopesSVG();
    wireTooltips(document.getElementById("vz-tl"));
    renderMap(); renderMols(); renderFr(); renderSot(); renderCo();
    wireTooltips(document.getElementById("vz-cs"));
    wireTooltips(document.getElementById("vz-trust"));
    wireChemistryHr(curated);
    wireTooltips(document.getElementById("vz-att"));
    wireTooltips(document.getElementById("vz-ppy"));
    app.querySelectorAll("[data-jump]").forEach((a) => a.addEventListener("click", (e) => {
      e.preventDefault();
      document.getElementById(a.dataset.jump).scrollIntoView({ behavior: "smooth", block: "start" });
    }));
  }

  // Included papers per publication year, and their running total. Years whose discovery is not finished
  // (screening, human check or extraction still open) are drawn hatched / hollow, so a low count is not read as few papers.
  function papersPerYearData() {
    const status = new Map((A.method?.years || []).map((y) => [y.year, y]));
    const count = new Map();
    for (const p of A.papers.filter((p) => !p.control)) count.set(+p.year, (count.get(+p.year) || 0) + 1);
    const years = [...new Set([...status.keys(), ...count.keys()])].sort((a, b) => a - b);
    let total = 0;
    return years.map((year) => {
      const y = status.get(year), n = count.get(year) || 0;
      total += n;
      const open = !y ? "not searched yet" : !y.check_passed ? (y.check.startsWith("pending") ? `human check pending (${y.check.replace(/^pending:\s*/, "")})` : y.check)
        : y.pending || y.awaiting_extraction ? `${plural(y.pending || y.awaiting_extraction, "paper")} awaiting extraction` : y.done ? "" : "in progress";
      return { year, n, total, open };
    });
  }

  // The years of the time charts: from the first year with an included paper (or still open); searched years before it
  // found nothing.
  function timelineYears() {
    const rows = papersPerYearData(), i = rows.findIndex((r) => r.n || r.open);
    return i < 0 ? rows : rows.slice(i);
  }

  function papersPerYearSVG(rows, cumulative) {
    const W = 460, H = 240, L = 34, R = 10, T = 12, B = 38;
    const max = Math.max(1, ...rows.map((r) => (cumulative ? r.total : r.n)));
    const step = niceStep(max, 6);
    const top = Math.ceil(max / step) * step;
    const band = (W - L - R) / rows.length;
    const x = (i) => L + band * (i + 0.5);
    const y = (v) => T + (1 - v / top) * (H - T - B);
    let g = `<defs><pattern id="ppy-hatch-${cumulative ? "c" : "n"}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="ppy-hatch" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>`;
    for (let v = 0; v <= top; v += step) g += `<line class="gridline" x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}"/><text class="axis-label" x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`;
    const labelEvery = rows.length > 12 ? 5 : 1;  // round years only, at 45° so they do not crowd
    rows.forEach((r, i) => {
      if (r.year % labelEvery === 0) g += `<text class="axis-label" x="${x(i)}" y="${H - B + 12}" text-anchor="end" transform="rotate(-45 ${x(i)} ${H - B + 12})">${r.year}</text>`;
    });
    if (cumulative) {
      const pts = rows.map((r, i) => `${x(i).toFixed(1)},${y(r.total).toFixed(1)}`);
      g += `<polygon class="ppy-area" points="${x(0).toFixed(1)},${y(0)} ${pts.join(" ")} ${x(rows.length - 1).toFixed(1)},${y(0)}"/>`;
      g += `<polyline class="ppy-line" points="${pts.join(" ")}"/>`;
    }
    rows.forEach((r, i) => {
      const tip = cumulative
        ? `<b>${rows[0].year}–${r.year}</b><br>${plural(r.total, "included paper")}${r.open ? `<br><span class="muted">${r.year} in progress: ${esc(r.open)}</span>` : ""}`
        : `<b>${r.year}</b><br>${plural(r.n, "included paper")}${r.open ? `<br><span class="muted">In progress: ${esc(r.open)}</span>` : ""}`;
      let mark;
      if (cumulative) {
        mark = `<circle class="ppy-dot${r.open ? " open" : ""}" cx="${x(i)}" cy="${y(r.total)}" r="4"/>`;
      } else {
        const w = Math.max(1.5, Math.min(28, band - (band > 8 ? 4 : 1.5))), h = y(0) - y(r.n), x0 = x(i) - w / 2;
        mark = r.n
          ? `<rect class="ppy-bar${r.open ? " open" : ""}" ${r.open ? `style="fill:url(#ppy-hatch-n)"` : ""} x="${x0.toFixed(2)}" y="${y(r.n).toFixed(2)}" width="${w.toFixed(2)}" height="${h.toFixed(2)}" rx="${Math.min(3, w / 2, h / 2).toFixed(2)}"/>`
          : r.open ? `<line class="ppy-zero" x1="${x0}" x2="${x0 + w}" y1="${y(0) - 1}" y2="${y(0) - 1}"/>` : "";
      }
      g += `<g data-tip="${esc(tip)}">${mark}<rect class="hit" x="${x(i) - band / 2}" y="${T}" width="${band}" height="${H - T - B}"/></g>`;
    });
    g += `<line class="ppy-base" x1="${L}" x2="${W - R}" y1="${y(0)}" y2="${y(0)}"/>`;
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${cumulative ? "Cumulative included papers by publication year" : "Included papers per publication year"}">${g}</svg>`;
  }

  function papersPerYearHTML() {
    const rows = papersPerYearData();
    if (!rows.length) return `<div class="empty">No papers yet.</div>`;
    const open = rows.filter((r) => r.open);
    return `<div class="ppy">
        <figure><figcaption class="small">Per year</figcaption><div class="chart ppy-chart">${papersPerYearSVG(rows, false)}</div></figure>
        <figure><figcaption class="small">Cumulative</figcaption><div class="chart ppy-chart">${papersPerYearSVG(rows, true)}</div></figure>
      </div>
      <div class="legend small ppy-legend"><span><span class="ppy-key"></span>Year done</span>${open.length ? `<span><span class="ppy-key open"></span>Year in progress (${open.map((r) => r.year).join(", ")})</span>` : ""}</div>
      <details class="small ppy-table"><summary>Show as table</summary>
        <table><thead><tr><th>Year</th><th class="num">Papers</th><th class="num">Cumulative</th><th>Status</th></tr></thead><tbody>
        ${rows.map((r) => `<tr><td>${r.year}</td><td class="num">${r.n}</td><td class="num">${r.total}</td><td>${r.open ? `In progress: ${esc(r.open)}` : "Done"}</td></tr>`).join("")}
        </tbody></table></details>`;
  }

  function viewPapers() {
    const starName = (id) => byId[id]?.name || id;
    // scans whose text is OCR (publisher's or the atlas's): their quotes were matched against OCR text
    const isOCR = (p) => p.text_source === "scan_ocr" || p.text_source === "scan_ocr_local";
    const nOCR = A.papers.filter(isOCR).length, nOutside = A.papers.filter((p) => p.outside_search).length;
    const rows = [...A.papers].sort((a, b) => b.year - a.year).map((p) => {
      const per = Object.entries(p.by_star || {});
      const badges = per.map(([sid, v]) => {
        if (v.status === "no_fulltext") return `<span class="badge bad">Full text unavailable</span>`;
        if (v.status !== "done") return `<span class="badge neutral">Pending</span>`;
        const s = v.audit_summary || {};
        const ok = (s.exact || 0) + (s.exact_moved || 0);
        return v.n_records ? `<span class="badge ${ok === v.n_records ? "ok" : "warn"}">${ok}/${v.n_records} verbatim</span>` : `<span class="badge neutral">No records</span>`;
      });
      const notes = per.filter(([, v]) => v.notes).map(([sid, v]) => `<div class="small muted" style="margin-top:4px">${per.length > 1 ? `<b>${esc(starName(sid))}:</b> ` : ""}${esc(v.notes)}</div>`).join("")
        + per.flatMap(([sid, v]) => (v.dropped_records || []).map((d) => `<div class="small amend">${per.length > 1 ? `<b>${esc(starName(sid))}:</b> ` : ""}Record removed during integration by ${esc(d.by)}: ${esc(d.species)} (${esc(STATUS_SHORT[d.status] || d.status)}). ${esc(d.reason)}</div>`)).join("");
      const extractor = [...new Set(per.map(([, v]) => v.provenance?.model).filter(Boolean))].join(", ");
      // Collapsed rows get one summary badge and one star pill so every row keeps the same height.
      const done = per.filter(([, v]) => v.status === "done").map(([, v]) => v);
      const nRec = done.reduce((n, v) => n + (v.n_records || 0), 0);
      const nOk = done.reduce((n, v) => n + (v.audit_summary?.exact || 0) + (v.audit_summary?.exact_moved || 0), 0);
      const summary = !per.length ? "" : nRec ? `<span class="badge ${nOk === nRec ? "ok" : "warn"}">${nOk}/${nRec} verbatim</span>` : done.length ? `<span class="badge neutral">No records</span>` : badges[0];
      const starPill = (sid) => byId[sid]?.status === "curated" ? `<a class="pill" href="#/star/${sid}">${esc(starName(sid))}</a>` : `<span class="pill">${esc(starName(sid))}</span>`;
      const stars = p.stars || [];
      const terms = [p.label, p.title, p.bibcode, p.doi, p.year, p.journal, ...stars.flatMap((sid) => [starName(sid), byId[sid]?.ascii, ...(byId[sid]?.aliases || [])])].filter(Boolean).map(norm);
      return { terms, ocr: isOCR(p), outside: !!p.outside_search, html: `<tr class="paper" tabindex="0" aria-expanded="false">
        <td style="white-space:nowrap"><b>${esc(p.label)}</b>${p.control ? ` <span class="pill pill-sm">control</span>` : ""}${scanTag(p) ? ` ${scanTag(p)}` : ""}${outsideTag(p) ? ` ${outsideTag(p)}` : ""}<div class="small muted journal">${esc(p.journal || "")} ${esc(p.volume || "")}${p.page ? `, ${esc(p.page)}` : ""}</div></td>
        <td class="paper-title"><div class="t">${esc(p.title)}</div><div class="when-open">${notes}
          <div class="small" style="margin-top:4px;display:flex;gap:12px;flex-wrap:wrap">
            ${p.doi ? `<a href="https://doi.org/${esc(p.doi)}" target="_blank" rel="noopener">DOI ↗</a>` : ""}
            ${p.pdf_url ? `<a href="${esc(p.pdf_url)}" target="_blank" rel="noopener">arXiv ↗</a>` : ""}
            <a href="https://ui.adsabs.harvard.edu/abs/${encodeURIComponent(p.bibcode)}" target="_blank" rel="noopener">ADS ↗</a>
            ${extractor ? `<span class="muted">extracted by ${esc(extractor)}</span>` : ""}</div></div></td>
        <td><span class="when-closed">${stars.length ? starPill(stars[0]) : ""}${stars.length > 1 ? ` <span class="pill">+${stars.length - 1}</span>` : ""}</span><span class="when-open">${stars.map(starPill).join(" ")}</span></td>
        <td class="num">${p.n_records ?? "—"}</td>
        <td><span class="when-closed">${summary}</span><span class="when-open">${badges.join(" ")}</span></td></tr>` };
    });
    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Papers</div>
      <h1>Papers</h1>
      <p class="lede" style="margin:10px 0 24px">The screened corpus, ${Math.min(...A.papers.map((p) => p.year))}–${Math.max(...A.papers.map((p) => p.year))}, including papers that yielded no records and deliberate negative controls. The extraction note explains each outcome.</p>
      <div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-bottom:26px">
        <div style="flex:1 1 320px;max-width:520px">${searchBox("pq", "Filter papers…", true)}</div>
        <label class="cx-toggle" title="Scanned papers whose text is OCR (the publisher's or the atlas's): their quotes were matched against OCR text, not the printed page. Untick to leave them out."><input type="checkbox" id="p-ocr"> Include OCR'd scans (${nOCR})</label>
        ${nOutside ? `<label class="cx-toggle" title="${esc(OUTSIDE_TIP)} Untick to see only the papers the search returned."><input type="checkbox" id="p-outside"> Include papers added outside the search (${nOutside})</label>` : ""}
      </div>
      <div id="papers-list"></div>`;
    const root = document.getElementById("papers-list"), state = { page: 0 };
    const input = document.getElementById("pq"), ocrBox = document.getElementById("p-ocr"), outBox = document.getElementById("p-outside");
    input.value = route.params.get("q") || "";
    ocrBox.checked = route.params.get("ocr") !== "0";
    if (outBox) outBox.checked = route.params.get("outside") !== "0";
    const render = () => {
      const q = norm(input.value);
      const shown = rows.filter((r) => (ocrBox.checked || !r.ocr) && (!outBox || outBox.checked || !r.outside) && (!q || r.terms.some((t) => t.includes(q))));
      root.innerHTML = shown.length ? `<div class="card"><div class="table-wrap"><table><thead><tr><th>Paper</th><th>Title · extraction note</th><th>Stars</th><th>Records</th><th>Audit</th></tr></thead><tbody>${pageOf(shown, state).map((r) => r.html).join("")}</tbody></table></div></div>${pagerHTML(state, shown.length, "papers")}` : `<div class="empty">No paper matches this filter.</div>`;
      root.querySelectorAll("tr.paper").forEach((tr) => {
        const toggle = () => {
          tr.classList.toggle("open");
          tr.setAttribute("aria-expanded", String(tr.classList.contains("open")));
        };
        tr.addEventListener("click", (e) => { if (!e.target.closest("a")) toggle(); });
        tr.addEventListener("keydown", (e) => { if (e.target === tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); toggle(); } });
      });
      wirePager(root, state, render);
    };
    const update = () => {
      state.page = 0;
      const q = new URLSearchParams();
      if (input.value) q.set("q", input.value);
      if (!ocrBox.checked) q.set("ocr", "0");
      if (outBox && !outBox.checked) q.set("outside", "0");
      history.replaceState(null, "", `#/papers${q.size ? "?" + q.toString() : ""}`);
      render();
    };
    input.addEventListener("input", update);
    ocrBox.addEventListener("change", update);
    outBox?.addEventListener("change", update);
    render();
  }

  function viewMethod() {
    const M = A.method || {};
    const REPO = "https://github.com/cbordiu/massive-star-molecules/blob/main/";
    const src = (path, label = path) => `<a href="${REPO}${path}" target="_blank" rel="noopener"><code>${esc(label)}</code></a>`;
    const years = M.years || [];
    const both = years.filter((y) => y.either != null);  // years screened by both screeners
    const sum = (list, f) => list.reduce((t, y) => t + (f(y) || 0), 0);
    const span = (list) => list.length ? `${Math.min(...list.map((y) => y.year))}–${Math.max(...list.map((y) => y.year))}` : "—";
    const models = [...new Set(A.records.map((r) => r.model).filter(Boolean))];
    const tally = A.records.reduce((t, r) => { const l = auditLevel(r); t[l] = (t[l] || 0) + 1; return t; }, {});
    const sha = (h) => `<span class="hash" title="${esc(h || "")}">${esc((h || "").slice(0, 12))}…</span>`;
    const scr = M.screeners || {};
    const ex = M.extraction || {};
    const samp = M.sample || { all_up_to_hits: 30, fraction: 0.1, minimum: 10 };

    // pipeline overview: each stage with the file that records it
    const stage = (n, title, what, file, human) => `<div class="pl-stage${human ? " human" : ""}"><div class="pl-n">${n}</div><div><b>${title}</b><div class="small muted">${what}</div><div class="small">${file}</div></div></div>`;
    const pipeline = `<div class="pipeline">
      ${stage(1, "Identification", "NASA ADS, two queries: by stellar class (Q1), one publication year at a time, then by name (Q2) for every star found", src("corpus/years", "corpus/years/<Y>/ads_results.json"))}
      ${stage(2, "Screening ×2", `Title and abstract, two independent models: A ${esc(scr.A?.model || "")}, B ${esc(scr.B?.model || "")}`, src("corpus/years", "screening.jsonl"))}
      ${stage(3, "Human check (gate)", "Every paper either screener passed, and a random sample of joint exclusions. Nothing is read in full before it passes.", src("corpus/years", "human_check.md"), true)}
      ${stage(4, "Full text", "PDF (arXiv, else publisher) converted to Markdown with page markers and figure text. Scans are flagged: their text is the publisher's OCR layer, or OCR made by the atlas where there is none", "corpus/text/ (local only)")}
      ${stage(5, "Extraction", `One read per paper by ${esc(ex.model || "")}: eligibility, targets, records, searches, stellar parameters; then a completeness pass`, src("extractions", "extractions/<bibcode>.json"))}
      ${stage(6, "Audit", "Deterministic string matching, no model: every quote on its page, every number in its quote", src("pipeline/verify.py"))}
      ${stage(7, "Stars", "Targets resolved in SIMBAD; class from the papers", src("pipeline/classify.py", "promote.py · classify.py"))}
      ${stage(8, "Site", "Records split by star; inventories compared, quantities kept with their paper", src("pipeline/build_site.py", "site/data/atlas.js"))}
    </div>`;

    // PRISMA-style flow, summed over the years screened by both screeners
    const nOut = A.papers.filter((p) => p.outside_search).length;
    const outc = (k) => sum(both, (y) => y.outcomes?.[k]);
    // per-year κ and check states, summarised (each year is in the table below)
    const kappas = both.map((y) => y.kappa).filter((k) => typeof k === "number").sort((a, b) => a - b);
    const quant = (q) => { const i = (kappas.length - 1) * q, lo = Math.floor(i); return kappas[lo] + (kappas[Math.ceil(i)] - kappas[lo]) * (i - lo); };
    const kappaNote = kappas.length ? `Cohen's κ median ${quant(0.5).toFixed(2)} (range ${kappas[0].toFixed(2)}–${kappas[kappas.length - 1].toFixed(2)}) over ${plural(kappas.length, "year")}; per year in the table below` : "κ not defined yet";
    const noHits = both.filter((y) => !y.hits).length, reopened = both.filter((y) => y.hits && !y.check_passed);
    const checkNote = `checks passed in ${both.filter((y) => y.hits && y.check_passed).length} of ${plural(both.length - noHits, "year")} with hits${reopened.length ? ` (reopened: ${reopened.map((y) => y.year).join(", ")})` : ""}${noHits ? `; ${plural(noHits, "year")} without hits` : ""}`;
    const down = `<div></div><div class="fl-arrow" aria-hidden="true">↓</div><div></div>`;
    const box = (title, n, note = "", cls = "") => `<div class="fl-box ${cls}"><div class="fl-n">${n}</div><div><b>${title}</b>${note ? `<div class="small muted">${note}</div>` : ""}</div></div>`;
    const flow = both.length ? `<div class="flow">
      <div class="fl-stage">Identification</div>
      ${box("Records identified", sum(both, (y) => y.hits), `ADS queries Q1 and Q2, ${span(both)}, unique hits${nOut ? `; includes ${plural(nOut, "paper")} added outside the search` : ""}`)}<div></div>
      ${down}
      <div class="fl-stage">Screening</div>
      ${box("Passed by either screener", sum(both, (y) => y.either), `A passed ${sum(both, (y) => y.passed.A)}, B passed ${sum(both, (y) => y.passed.B)}; ${kappaNote}`)}
      ${box("Excluded by both screeners", sum(both, (y) => y.joint), "by reason code below; a random sample is checked by hand", "out")}
      ${down}
      <div class="fl-stage">Human check</div>
      ${box("Confirmed for full text", sum(both, (y) => y.confirmed), `${sum(both, (y) => y.confirmed) - sum(both, (y) => y.confirmed_joint)} passed papers the check kept${sum(both, (y) => y.confirmed_joint) ? `, plus ${sum(both, (y) => y.confirmed_joint)} joint exclusion(s) overturned` : ""}; ${checkNote}`)}
      <div class="fl-side">${box("Dropped by the human check", sum(both, (y) => y.dropped), "overturned inclusions, each with a note", "out")}
        ${sum(both, (y) => y.kept_out) ? box("Kept excluded by an earlier verdict", sum(both, (y) => y.kept_out), "passed by one screener after the check had kept it out", "out") : ""}
        ${sum(both, (y) => y.awaiting_verdict) ? box("Awaiting a verdict", sum(both, (y) => y.awaiting_verdict), "rows added after the check was filled (maser papers of v5, second screener)", "out wait") : ""}</div>
      ${down}
      <div class="fl-stage">Eligibility (full text)</div>
      ${box("Full text assessed", outc("included") + outc("excluded"), `${outc("no_fulltext")} without retrievable full text (an outcome, retried when a PDF is added)${sum(both, (y) => y.awaiting_extraction) ? `; ${sum(both, (y) => y.awaiting_extraction)} confirmed but not yet extracted` : ""}`)}
      ${box("Excluded at full text", outc("excluded"), "with code and quote", "out")}
      ${down}
      <div class="fl-stage">Included</div>
      ${box("Papers in the atlas", outc("included"), `${A.stars.filter((s) => s.status === "curated").length} stars, ${A.records.length} records${nOut ? `; ${outc("included") - nOut} papers come from the search and ${nOut} were added outside it (flagged in <a href="#/papers">Papers</a>)` : ""}`, "in")}<div></div>
    </div>` : `<div class="empty">No year has been screened by both screeners yet.</div>`;

    const yearRows = years.map((y) => `<tr>
      <td><b>${y.year}</b></td><td class="num">${y.query_version ?? "—"}</td><td class="num">${y.hits}</td>
      <td class="num">${y.passed.A ?? "—"}</td><td class="num">${y.screened.B ? y.passed.B : "—"}</td>
      <td class="num">${y.either ?? "—"}</td><td class="num">${y.kappa ?? "—"}</td>
      <td class="small">${esc(y.check)}</td>
      <td class="num">${y.outcomes.included}</td><td class="num">${y.outcomes.excluded}</td><td class="num">${y.outcomes.no_fulltext}</td>
      <td>${y.done ? `<span class="badge ok">done</span>` : `<span class="badge neutral">in progress</span>`}</td></tr>`).join("");

    const codeCount = (code, who) => sum(years, (y) => who === "ft" ? y.fulltext_codes?.[code] : y.codes?.[who]?.[code]);
    const codeRows = (M.exclusion_codes || []).map((c) => `<tr><td><code>${esc(c.code)}</code></td><td class="small">${esc(c.meaning)}</td>
      <td class="num">${codeCount(c.code, "A")}</td><td class="num">${codeCount(c.code, "B")}</td><td class="num">${codeCount(c.code, "ft")}</td></tr>`).join("");

    app.innerHTML = `
      <div class="crumbs"><a href="#/">Atlas</a> / Method</div>
      <h1>Method</h1>
      <p class="lede" style="margin:10px 0 8px">How papers enter the atlas and how every value is traced to its source. The search follows the stages of a systematic review (PRISMA 2020): identification, screening, eligibility, inclusion. This page is generated from the pipeline's own records (protocol version ${esc(M.protocol?.version || "?")}, ${esc(M.protocol?.date || "")}); the full protocol is ${src("docs/protocol.md")}.</p>

      <nav class="toc small">${[["overview", "Overview"], ["flow", "Flow of papers"], ["eligibility", "Eligibility"], ["identification", "Identification"], ["screening", "Screening"], ["check", "Human check"], ["extraction", "Extraction"], ["audit", "Audit"], ["stars", "Stars and classes"], ["compare", "What is compared"], ["provenance", "Provenance"], ["changes", "Protocol changes"], ["limits", "Limitations"]].map(([id, l]) => `<a href="#/method" data-jump="${id}">${l}</a>`).join("")}</nav>

      <section id="m-overview"><h2>Overview</h2>
        <p>A model proposes, a script checks. Language models screen abstracts and read full texts, inside a locked-down call that can only return JSON matching a schema (no tools, no files, no web). Everything they return is checked by deterministic code or by a person, and each step leaves a file in the repository.</p>
        ${pipeline}
      </section>

      <section id="m-flow"><h2>Flow of papers</h2>
        <p class="small muted">Totals over the years screened by both screeners (${span(both)}). Full-text outcomes are counted from the extraction files, so a check reopened for rows added later (the maser papers of protocol v5) does not hide papers already in the atlas.</p>
        ${flow}
        <details class="by-year" style="margin-top:22px"><summary><h3 style="display:inline">By year</h3> <span class="small muted">${plural(years.length, "year")}</span></summary>
        <div class="card" style="margin-top:10px"><div class="table-wrap"><table>
          <thead><tr><th>Year</th><th class="num">Query v.</th><th class="num">Hits</th><th class="num">Passed A</th><th class="num">Passed B</th><th class="num">Either</th><th class="num">κ</th><th>Human check</th><th class="num">Included</th><th class="num">Excl. at full text</th><th class="num">No full text</th><th>Status</th></tr></thead>
          <tbody>${yearRows}</tbody></table></div></div></details>
        <p class="small muted" style="margin-top:8px">Each year's record is in <code>corpus/years/&lt;Y&gt;/</code>: the query and its run date, the raw ADS results, every screening decision, the human check, and a generated summary. Years were run from the most recent backwards.</p>
      </section>

      <section id="m-eligibility"><h2>Eligibility criteria</h2>
        <div class="card pad"><p style="margin-top:0">A paper is included if it reports <b>its own observations</b> (new data, or a reanalysis of existing data) of <b>molecules</b> (detections, tentative detections or upper limits) in the <b>circumstellar environment</b> of an <b>evolved massive star</b>.</p>
        <dl class="kv">
          <dt>Stars</dt><dd>Luminous blue variables and candidates, yellow hypergiants and post-red supergiants, red supergiants, B[e] supergiants, Wolf-Rayet stars, and other evolved massive stars. Galactic and extragalactic.</dd>
          <dt>Environment</dt><dd>Winds, shells, ejecta, discs and tori, extended molecular atmospheres (MOLspheres); molecular gas in WR wind bubbles and ring nebulae, and swept-up gas associated with the star (its origin is recorded at extraction).</dd>
          <dt>Molecules</dt><dd>Molecules and molecular ions, including PAHs and fullerenes. Not atoms, atomic ions, recombination lines or dust.</dd>
          <dt>Masers</dt><dd>In scope from protocol v5: maser lines count as molecular observations, alone or with thermal lines, and are recorded for the inventory without quantities.</dd>
          <dt>Papers</dt><dd>Refereed research articles.</dd>
          <dt>Out of scope</dt><dd>Theory-only papers (models, simulations, laboratory work without observations of the star); molecules only cited from other work; photospheric bands used only for classification.</dd>
        </dl></div>
        <h3 style="margin-top:18px">Exclusion codes</h3>
        <div class="card"><div class="table-wrap"><table>
          <thead><tr><th>Code</th><th>Meaning</th><th class="num">Screener A</th><th class="num">Screener B</th><th class="num">At full text</th></tr></thead>
          <tbody>${codeRows}</tbody></table></div></div>
        <p class="small muted" style="margin-top:8px">Counts over all years. A screener gives the first code that applies, in the order of the screening prompt; the two screeners may give different codes to the same paper. <code>EX-MASER</code> is routed to full text from v5. An included paper has code <code>IN</code> (or <code>MAYBE</code> at screening).</p>
      </section>

      <section id="m-identification"><h2>Identification</h2>
        <p>Two NASA ADS queries, restricted to refereed astronomy journal articles: one by stellar class (Q1), run once per publication year, and then one by name (Q2) for every star studied by a paper already included. The record of identification is the saved result list (bibcodes, titles, hit counts), not the query string, since ADS's index changes. Query version ${esc(M.queries?.version ?? "")}.</p>
        <div class="eyebrow">Filter</div><pre class="code">${esc(M.queries?.filter || "")}</pre>
        <div class="eyebrow">Q1, discovery by stellar class (phase 1)</div><pre class="code">${esc(M.queries?.Q1 || "")}</pre>
        <div class="eyebrow">Q2, by name for each discovered star (phase 2)</div><pre class="code">${esc(M.queries?.Q2 || "")}</pre>
        <p class="small muted">No star gets a search of its own before it has been discovered by Q1, so every star in the corpus entered the same way. Reference lists of included papers are not checked. A recall check counts how many papers of the hand-selected prototype corpus Q1 returns for each year.</p>
      </section>

      <section id="m-screening"><h2>Screening</h2>
        <div class="card"><div class="table-wrap"><table>
          <thead><tr><th>Screener</th><th>Model</th><th>Effort</th><th>Prompt</th><th>Schema</th></tr></thead>
          <tbody>${Object.entries(scr).map(([k, v]) => `<tr><td><b>${k}</b></td><td>${esc(v.model)}</td><td>${esc(v.effort)}</td><td>${sha(v.prompt_sha256)}</td><td>${sha(v.schema_sha256)}</td></tr>`).join("")}</tbody></table></div></div>
        <ul class="small" style="margin-top:12px">
          <li>Each screener decides every hit on its title and abstract: <b>include</b>, <b>maybe</b> or <b>exclude</b>, with a reason code, a verbatim quote (string-matched against the abstract) and the target stars as written. Screening leans towards <i>maybe</i>, because abstracts often leave out molecules reported in the body.</li>
          <li>The screeners are independent: same prompt and schema, neither sees the other's decision, and neither is shown any list of known stars.</li>
          <li>A paper goes to the human check if <b>either</b> screener passes it. Agreement is reported per year as Cohen's κ on the pass/exclude decision (table above).</li>
          <li>Containment: Claude runs through Claude Code with no tools at all; the Codex CLI runs in a read-only sandbox with every tool, web search and plugin disabled, in an empty directory. An answer that shows any tool use is rejected.</li>
        </ul>
      </section>

      <section id="m-check"><h2>Human check (gate)</h2>
        <ul class="small">
          <li>The check lists every paper that either screener passed, with both decisions (disagreements marked <i>split</i>), and a random sample of the papers both excluded: all of them in years with ${samp.all_up_to_hits} hits or fewer, otherwise ${Math.round(samp.fraction * 100)}% (minimum ${samp.minimum}), drawn with the year as seed.</li>
          <li>Each row gets <i>agree</i> or <i>overturn</i>, with a note for every overturn. Verdicts are the user's; the pipeline never fills them.</li>
          <li>More than one overturned joint exclusion fails the year: the criteria or prompt are fixed and the year is re-screened.</li>
          <li>A filled check is never rewritten. Rows added later (a second screener, the maser papers of v5, a sample top-up) are appended under their own heading, and each verdict keeps the meaning of the section it was given in.</li>
          <li>No full text of a year is read before its check passes (${src("pipeline/gate.py")}).</li>
        </ul>
      </section>

      <section id="m-extraction"><h2>Full text and extraction</h2>
        <p>One call per paper to ${esc(ex.model || "")}, under the extraction contract (${src("pipeline/prompt.md")} + ${src("pipeline/schema.json")}, whose hashes are stored with every extraction). It returns:</p>
        <dl class="kv card pad">
          <dt>Eligibility</dt><dd>Included, or excluded with a code, a verbatim quote and its page.</dd>
          <dt>Targets</dt><dd>The evolved massive stars with eligible molecular data, as the paper names them.</dd>
          <dt>Records</dt><dd>One per species (isotopologue) per target, with its status (detected, tentative, not detected), transitions, region, facility, the searches it came from, whether its lines are thermal or maser, and its own quote.</dd>
          <dt>Quantities</dt><dd>Headline values only: the paper's summary value, or a min–max range across components with a quote for each end. No per-line intensities, widths or velocities, except the upper limit of a non-detection. Every value has its own quote containing the number as printed, and the method behind it.</dd>
          <dt>Searches</dt><dd>Each observational setup (facility, spectral coverage, sensitivity, beam), with a quote, so that "not observed" can be told from "observed, not detected".</dd>
          <dt>Stellar parameters</dt><dd>As the paper states them, cited (this paper, or the work it adopts them from); a script checks that each number appears in the paper.</dd>
        </dl>
        <p class="small muted">A second call (the completeness pass, ${src("pipeline/completeness_prompt.md", "completeness_prompt.md")}) gets the paper and the first answer and returns only what was left out; a script merges it without changing or dropping anything. The paper goes to the model as Markdown with page markers, tables with their headers, and the text inside figures. A paper with no retrievable PDF is recorded as <i>no full text</i>, an outcome, not an exclusion.</p>
      </section>

      <section id="m-audit"><h2>Audit</h2>
        <p>${src("pipeline/verify.py")} is deterministic: string matching after Unicode and whitespace normalisation, no model. It checks that each quote is in the paper on its stated page (moving the page when the quote is found elsewhere), and that each number appears in its own quote; for a range, the minimum in one quote and the maximum in the other. Failures are shown on the site, never hidden. A quote is only changed through ${src("pipeline/amend.py")}, which keeps the original and logs the reason.</p>
        <div class="tiles">
          <div class="tile card"><div class="v">${tally.ok || 0}</div><div class="l"><span class="badge ok">Quote verified</span></div></div>
          <div class="tile card"><div class="v">${tally.warn || 0}</div><div class="l"><span class="badge warn">Needs a look</span></div></div>
          <div class="tile card"><div class="v">${tally.bad || 0}</div><div class="l"><span class="badge bad">Quote not found</span></div></div>
        </div>
        <p class="small muted" style="margin-top:10px">A verified quote proves the text exists in the paper, not that the model read it correctly. Recall and meaning are measured against a hand-made known-answer set (${src("extractions/bench/known_answers.json", "known_answers.json")}, draft). A breakdown by text source (typeset, publisher OCR, OCR by the atlas) is on <a href="#/visualizations">Visualizations</a>.</p>
      </section>

      <section id="m-stars"><h2>Stars and classes</h2>
        <ul class="small">
          <li>Target names are resolved in SIMBAD (${src("pipeline/promote.py")}); names SIMBAD does not resolve get a reasoned entry in ${src("pipeline/star_overrides.json", "star_overrides.json")}.</li>
          <li>A star's class comes from the papers (${src("pipeline/classify.py")}), first that applies: the paper's own class for the target (an override with its quote); the class implied by a cited spectral type (a class word such as YHG or LBV, or an MK type with a luminosity class: K/M I → RSG, F/G Ia0/Ia+ → YHG, F/G I → YSG, O/B/A I → BSG); SIMBAD's object type; the generic class. Each star page says where its class comes from, and what SIMBAD lists when it differs.</li>
          <li>A star whose nature the papers leave in doubt (V838 Mon, the remnant of a luminous red nova) carries a warning and is counted in no class group or total; it stays in the atlas for its molecules.</li>
          <li>Stellar parameters are listed per paper. Where a single value is shown (cards, lists, the star colour), it is the first value a paper gives, never a combination across papers. In the data, each value is kept as printed, with a number in one unit per kind: T<sub>eff</sub> in K, luminosity as log L/L<sub>☉</sub>, distance in kpc, masses in M<sub>☉</sub>, mass-loss rates in M<sub>☉</sub> yr<sup>−1</sup>, velocities in km s<sup>−1</sup>, radius in R<sub>☉</sub> (none for an angular radius) and age in years.</li>
        </ul>
      </section>

      <section id="m-compare"><h2>What is compared</h2>
        <p class="small">Inventories are compared; quantities are not. Values from different papers rest on different methods (RADEX/LVG, LTE, analytical models) and assumptions (source size, H<sub>2</sub> reference, distance), so they are listed with their paper and method, never placed on a shared axis or combined. Ratios measured within one paper are shown as indications. "No record" (no paper reports the species for the star) is kept distinct from "not detected" (a paper searched and reports a non-detection), and the band comparison uses the recorded searches to tell "not observed" from "observed, not reported".</p>
      </section>

      <section id="m-provenance"><h2>Provenance</h2><dl class="kv card pad">
        <dt>Protocol</dt><dd>Version ${esc(M.protocol?.version || "")} (${esc(M.protocol?.date || "")}), ${src("docs/protocol.md")}</dd>
        <dt>Extraction model</dt><dd>${models.map(esc).join(", ")} (current default ${esc(ex.model || "")})</dd>
        <dt>Extraction prompt</dt><dd>${sha(ex.prompt_sha256)}</dd>
        <dt>Extraction schema</dt><dd>${sha(ex.schema_sha256)}</dd>
        <dt>Completeness prompt</dt><dd>${sha(ex.completeness_prompt_sha256)}</dd>
        <dt>Per extraction</dt><dd>Model, effort, CLI version, session id, prompt, schema and source hashes, token usage, every attempt.</dd>
        <dt>History</dt><dd>One git commit per pipeline step: a contract change, a screening, a human check, an extraction batch. Model output is committed under the model's name, verdicts under the user's.</dd>
        <dt>Copyright</dt><dd>Full texts stay local. Only facts, short verbatim quotes and links are published.</dd>
        <dt>Data built</dt><dd>${esc(A.generated)}</dd>
      </dl></section>

      <section id="m-changes"><h2>Protocol changes</h2>
        <div class="card pad"><ul class="small" style="margin:0">${(M.protocol?.changes || []).map((c) => `<li><b>${esc(c.version)}</b> (${esc(c.date)}): ${esc(c.text)}</li>`).join("")}</ul></div>
        <p class="small muted" style="margin-top:8px">Each change is dated with its reason in ${src("docs/protocol.md")}; decisions behind the contract are in ${src("docs/status-review-2026-09-30.md", "status-review")}.</p>
      </section>

      <section id="m-limits"><h2>Limitations</h2>
        <ul class="small">
          <li>One database (NASA ADS), searched by title and abstract. A paper is missed if they name neither a stellar class nor a star already found, or no molecule the queries list. Reference lists are not checked.</li>
          <li>One extraction model. The audit checks that quotes exist, not that they were read correctly; a second, independent extraction waits for the known-answer set.</li>
          <li>Discovery covers ${span(years.filter((y) => y.done))} so far${years.some((y) => !y.done) ? `; ${years.filter((y) => !y.done).map((y) => y.year).join(", ")} are in progress` : ""}.</li>
          <li>The protocol is versioned in the repository but not registered externally.</li>
        </ul>
      </section>`;
    app.querySelectorAll(".toc [data-jump]").forEach((a) => a.addEventListener("click", (e) => {
      e.preventDefault();
      document.getElementById(`m-${a.dataset.jump}`).scrollIntoView({ behavior: "smooth", block: "start" });
    }));
  }

  // ---------- router ----------
  function route() {
    const [path, query = ""] = (location.hash || "#/").split("?");
    const [, name = "", arg = ""] = path.split("/");
    route.params = new URLSearchParams(query);
    setActiveNav(name);
    tooltip.hidden = true;
    const views = { "": viewHome, stars: viewStars, star: () => viewStar(decodeURIComponent(arg)), molecules: viewMolecules, compare: viewCompare, molecule: () => viewMolecule(decodeURIComponent(arg)), papers: viewPapers, visualizations: viewViz, method: viewMethod };
    (views[name] || viewHome)();
    window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", route);

  // ---------- theme ----------
  const root = document.documentElement;
  try { const t = localStorage.getItem("cse-theme"); if (t) root.dataset.theme = t; } catch (_) {}
  document.getElementById("theme-toggle").addEventListener("click", () => {
    const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("cse-theme", root.dataset.theme); } catch (_) {}
  });

  document.getElementById("footer-generated").textContent = `Data built ${A.generated.slice(0, 10)} · ${A.records.length} records`;
  route();
})();
