#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Ripple Nucleus 9 V5 consolidation - per PREREG-V5.md frozen before code."""
import json
from audit import R_MEMB
from audit_v3 import simulate3

def run_set(seeds):
    out, claims = {}, {}
    adj = simulate3(seeds)
    col = dict(steps=200, impulse_at=150, impulse_node=1)
    c_unp = simulate3(seeds, config="unpaired", coupling="none", **col)
    c_mean = simulate3(seeds, coupling="mean", **col)
    c_rep = simulate3(seeds, coupling="repair", **col)
    c_wrong = simulate3(seeds, coupling="wrong", **col)
    out["collision"] = {"unpaired": c_unp["node1_err"], "mean": c_mean["node1_err"],
                        "repair": c_rep["node1_err"], "wrong": c_wrong["node1_err"]}
    claims["R1"] = c_rep["node1_err"] < 0.80 * c_unp["node1_err"]
    claims["R2"] = c_rep["node1_err"] < c_mean["node1_err"]
    claims["R3"] = c_wrong["node1_err"] > 1.50 * c_rep["node1_err"]
    wiener15 = simulate3(seeds, observer="wiener", obs_sigma=0.15)
    ung15 = simulate3(seeds, observer="ungated_common", obs_sigma=0.15)
    wiener05 = simulate3(seeds, observer="wiener", obs_sigma=0.05)
    hub = simulate3(seeds, hub=True)
    out["observer"] = {"adj_ring": adj["ring_err"], "wiener15_ring": wiener15["ring_err"],
                       "ungated15_ring": ung15["ring_err"],
                       "wiener05_ring": wiener05["ring_err"], "hub_ring": hub["ring_err"]}
    claims["W1"] = wiener15["ring_err"] < ung15["ring_err"]
    claims["W2"] = wiener15["ring_err"] < adj["ring_err"]
    claims["C1"] = (wiener05["ring_err"] < adj["ring_err"]
                    and wiener05["ring_err"] < 0.85 * hub["ring_err"])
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
    best = simulate3(seeds, coupling="repair", observer="wiener", obs_sigma=0.15)
    c_best = simulate3(seeds, coupling="repair", observer="wiener",
                       obs_sigma=0.15, **col)
    out["best"] = {"err": best["err"], "adj_err": adj["err"],
                   "spread": best["spread"], "max_r": best["max_r"],
                   "collision_node1": c_best["node1_err"]}
    claims["B1"] = (best["err"] < 0.90 * adj["err"] and best["spread"] > 0.50
                    and best["max_r"] <= R_MEMB + 1e-9)
    claims["B2"] = c_best["node1_err"] < 0.80 * c_unp["node1_err"]
    return out, claims

if __name__ == "__main__":
    sets = {"A": list(range(2026132701, 2026132829)),
            "B": list(range(2026133701, 2026133829))}
    results = {}
    for name, seeds in sets.items():
        out, claims = run_set(seeds)
        results[name] = {"metrics": out, "claims": claims,
                         "score": f"{sum(claims.values())}/{len(claims)}"}
        print(name, results[name]["score"],
              {k: v for k, v in claims.items() if not v} or "all pass")
    with open("results_v5.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
