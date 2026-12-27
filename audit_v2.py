#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from audit import simulate

def run_set(seeds):
    out, claims = {}, {}
    adj = simulate(seeds, config="adj_pairs")
    opp = simulate(seeds, config="pairs")
    unp = simulate(seeds, config="unpaired")
    atri = simulate(seeds, config="adj_triples")
    otri = simulate(seeds, config="triples")
    all9 = simulate(seeds, config="all9")
    aquad = simulate(seeds, config="adj_quads")
    for k, r in [("adj_pairs", adj), ("opp_pairs", opp), ("unpaired", unp),
                 ("adj_triples", atri), ("opp_triples", otri),
                 ("adj_quads", aquad), ("all9", all9)]:
        out[k] = {m: r[m] for m in ("err", "centre_err", "ring_err",
                                    "pair_d", "adj_d", "spread")}
    claims["V1"] = adj["err"] < 0.70 * opp["err"]
    claims["V2"] = adj["adj_d"] < unp["adj_d"]
    claims["V3"] = (atri["spread"] > all9["spread"] + 0.05
                    and atri["err"] < otri["err"])
    cp = simulate(seeds, config="adj_pairs", steps=200, impulse_at=150,
                  impulse_node=1)
    cu = simulate(seeds, config="unpaired", steps=200, impulse_at=150,
                  impulse_node=1)
    out["collision1"] = {"pairs_node1": cp["node1_err"],
                         "unpaired_node1": cu["node1_err"]}
    claims["V4"] = cp["node1_err"] < 0.80 * cu["node1_err"]
    t0 = simulate(seeds, config="adj_pairs", T=0.0, displaced=True, capture=True)
    t1 = simulate(seeds, config="adj_pairs", T=0.005, displaced=True, capture=True)
    t2 = simulate(seeds, config="adj_pairs", T=0.09, displaced=True, capture=True)
    out["temp_capture"] = {"T0": t0["err"], "T0.005": t1["err"], "T0.09": t2["err"]}
    claims["V5"] = t1["err"] < t0["err"] and t2["err"] > 2 * t1["err"]
    rip = simulate(seeds, config="adj_pairs", ripple=0.15)
    nor = simulate(seeds, config="adj_pairs", ripple=0.0)
    out["ripple"] = {"coh_on": rip["coherence"], "coh_off": nor["coherence"]}
    claims["V6"] = rip["coherence"] > nor["coherence"] + 0.20
    ung = simulate(seeds, config="adj_pairs", observer="ungated", obs_gain=0.6)
    gat = simulate(seeds, config="adj_pairs", observer="gated", obs_gain=0.6)
    out["observer"] = {"ro_err": adj["err"], "ungated_err": ung["err"],
                       "gated_err": gat["err"], "abstention": gat["abstention"]}
    claims["V7"] = ung["err"] > 1.30 * adj["err"] and gat["err"] < ung["err"]
    hub = simulate(seeds, config="adj_pairs", hub=True)
    out["hub_adj"] = {"ring_err": hub["ring_err"], "err": hub["err"]}
    claims["V8"] = hub["ring_err"] < adj["ring_err"]
    return out, claims

if __name__ == "__main__":
    sets = {"A": list(range(2026124701, 2026124829)),
            "B": list(range(2026125701, 2026125829))}
    results = {}
    for name, seeds in sets.items():
        out, claims = run_set(seeds)
        results[name] = {"metrics": out, "claims": claims,
                         "score": f"{sum(claims.values())}/{len(claims)}"}
        print(name, results[name]["score"],
              {k: v for k, v in claims.items() if not v} or "all pass")
    with open("results_v2.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
