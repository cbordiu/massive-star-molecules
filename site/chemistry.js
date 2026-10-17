/* Inventory queries and cited HR positions. No quantities are combined. */
(() => {
  "use strict";
  const rank = { detected: 0, tentative: 1, not_detected: 2 };
  const emissions = ["any", "thermal", "maser"];
  const emissionMatches = (record, emission = "any") => {
    const kind = record.emission || "thermal"; // pre-v5 records
    return emission === "any" || kind === emission || kind === "thermal_and_maser";
  };
  function bestStatus(records, keys, emission = "any") {
    const selected = new Set(keys);
    let best = null;
    for (const r of records) {
      if (!selected.has(r.species) || !emissionMatches(r, emission) || !(r.status in rank)) continue;
      if (best === null || rank[r.status] < rank[best]) best = r.status;
    }
    return best; // null means no record, never an inferred non-detection
  }
  const matchesInventory = (records, rules, emission = "any") => rules.every((rule) =>
    bestStatus(records, [rule.species], emission) === rule.status);
  function readQuery(params, species) {
    let rules = [];
    try {
      const value = JSON.parse(params.get("inventory") || "[]");
      if (Array.isArray(value)) rules = value.filter((r) => r && Object.hasOwn(species, r.species) && Object.hasOwn(rank, r.status))
        .map((r) => ({ species: r.species, status: r.status }));
    } catch (_) { /* an invalid URL starts with no conditions */ }
    return { rules, emission: emissions.includes(params.get("emission")) ? params.get("emission") : "any" };
  }
  function hrParameters(star) {
    const usable = (p, key) => p.param === key && Number.isFinite(p.numeric)
      && (key !== "teff" || p.numeric > 0) && !["upper", "lower"].includes(p.limit);
    const temperatures = (star.params || []).filter((p) => usable(p, "teff"));
    const luminosities = (star.params || []).filter((p) => usable(p, "luminosity"));
    if (!temperatures.length || !luminosities.length) return null;
    // Prefer a paper that provides both; retain separate sources if no paper does.
    for (const te of temperatures) {
      const lu = luminosities.find((p) => p.bibcode && p.bibcode === te.bibcode);
      if (lu) return { te, lu };
    }
    return { te: temperatures[0], lu: luminosities[0] };
  }
  globalThis.AtlasChemistry = { emissionMatches, bestStatus, matchesInventory, readQuery, hrParameters };
})();
