#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Ripple Nucleus 9 V4 - per PREREG-V4.md frozen before this code."""
import json
from audit import R_MEMB
from audit_v3 import simulate3

def run_set(seeds):
    out, claims = {}, {}
    adj = simulate3(seeds)
    obs = {}
    for name in ("ungated_common", "deadband20", "wiener", "windowed"):
        obs[name] = simulate3(seeds, observer=name, obs_sigma=0.15)
    out["observer_degraded"] = {"adj_ring": adj["ring_err"],
        **{k: {"ring_err": v["ring_err"], "abstention": v["abstention"]}
           for k, v in obs.items()}}
    claims["W1"] = obs["wiener"]["ring_err"] < obs["ungated_common"]["ring_err"]
    claims["W2"] = obs["wiener"]["ring_err"] < adj["ring_err"]
    claims["W3"] = obs["windowed"]["ring_err"] < obs["ungated_common"]["ring_err"]
    claims["W4"] = obs["deadband20"]["ring_err"] < obs["ungated_common"]["ring_err"]
    col = dict(steps=200, impulse_at=150, impulse_node=1)
    c_unp = simulate3(seeds, config="unpaired", coupling="none", **col)
    c_rep = simulate3(seeds, coupling="repair", **col)
    out["collision"] = {"unpaired": c_unp["node1_err"], "repair": c_rep["node1_err"]}
    claims["R1"] = c_rep["node1_err"] < 0.80 * c_unp["node1_err"]
    grid = [0.0, 0.002, 0.005, 0.01, 0.02, 0.04]
    ann = {T: simulate3(seeds, T=T, capture2=True, displaced_offset=True,
                        anneal=True)["err"] for T in grid}
    best_T = min((T for T in grid if T > 0), key=lambda T: ann[T])
    out["temperature"] = {"annealed": {str(k): v for k, v in ann.items()},
                          "best_T": best_T}
    claims["T1"] = ann[best_T] < 0.90 * ann[0.0] and best_T < max(grid)
    rip35 = simulate3(seeds, ripple=0.15, omega=0.35)
    rip12 = simulate3(seeds, ripple=0.15, omega=1.2)
    norip = simulate3(seeds, ripple=0.0)
    out["ripple"] = {"coh_0.35": rip35["coherence"], "coh_1.2": rip12["coherence"],
                     "coh_none": norip["coherence"]}
    claims["F1"] = (rip35["coherence"] > norip["coherence"] + 0.20
                    and rip35["coherence"] > rip12["coherence"] + 0.10)
    best = simulate3(seeds, coupling="repair", observer="gated_common")
    out["best"] = {"err": best["err"], "adj_err": adj["err"],
                   "spread": best["spread"], "max_r": best["max_r"]}
    claims["B1"] = (best["err"] < 0.90 * adj["err"] and best["spread"] > 0.50
                    and best["max_r"] <= R_MEMB + 1e-9)
    return out, claims

if __name__ == "__main__":
    sets = {"A": list(range(2026130701, 2026130829)),
            "B": list(range(2026131701, 2026131829))}
    results = {}
    for name, seeds in sets.items():
        out, claims = run_set(seeds)
        results[name] = {"metrics": out, "claims": claims,
                         "score": f"{sum(claims.values())}/{len(claims)}"}
        print(name, results[name]["score"],
              {k: v for k, v in claims.items() if not v} or "all pass")
    with open("results_v4.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
