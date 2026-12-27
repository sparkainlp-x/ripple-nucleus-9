#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Ripple Nucleus 9 V3 - classical toy. Abstract pairs, no physics claim.
Mechanisms per PREREG-V3.md (frozen before this code)."""
import json, math
import numpy as np
from audit import anchors, PARTITIONS, R_MEMB, ALPHA, BETA

ADJ_PAIRS = [(1, 2), (3, 4), (5, 6), (7, 8)]

def simulate3(seeds, config="adj_pairs", T=0.01, steps=300, membrane=True,
              coupling="mean", observer=None, capture2=False, displaced_offset=False,
              anneal=False, ripple=0.0, omega=0.35, impulse_node=None,
              impulse_at=None, hub=False, obs_sigma=0.05):
    rngs = [np.random.default_rng(s) for s in seeds]
    n = len(seeds)
    est_hist = []
    A = anchors()
    x = np.tile(A, (n, 1, 1)).astype(float)
    if displaced_offset:
        x = x + np.array([0.6, 0.0])
    groups = PARTITIONS[config]
    max_r = 0.0
    radial_hist = []
    abstain = total_obs = 0
    for t in range(steps):
        if impulse_at is not None and t == impulse_at and impulse_node is not None:
            x[:, impulse_node, :] += 0.8
        dx = np.zeros_like(x)
        if coupling == "mean":
            for g in groups:
                if len(g) > 1:
                    mean = x[:, g, :].mean(axis=1, keepdims=True)
                    dx[:, g, :] += ALPHA * (mean - x[:, g, :])
        elif coupling in ("repair", "wrong"):
            for i, j in ADJ_PAIRS:
                for node, partner in ((i, j), (j, i)):
                    d_partner = np.linalg.norm(x[:, partner, :] - A[partner], axis=1)
                    health = np.exp(-d_partner**2 / (2 * 0.3**2))
                    target = A[node] if coupling == "repair" else A[partner]
                    dx[:, node, :] += 0.18 * health[:, None] * (target[None] - x[:, node, :])
        if hub:
            dx[:, 1:, :] += 0.10 * (x[:, [0], :] - x[:, 1:, :])
            dx[:, 0, :] += 0.10 * (x[:, 1:, :].mean(axis=1) - x[:, 0, :])
        if capture2:
            d = np.linalg.norm(A[None] - x, axis=2, keepdims=True)
            beta = np.where(d < 0.45, 0.25, 0.001)
            dx += beta * (A[None] - x)
        else:
            dx += BETA * (A[None] - x)
        if ripple > 0:
            r = np.linalg.norm(A, axis=1)
            phase = np.sin(omega * t - 2.0 * r)
            dirs = np.zeros_like(A); dirs[1:] = A[1:]
            dx += ripple * phase[None, :, None] * dirs[None]
        Tt = 0.0 if (anneal and t >= steps // 2) else T
        noise = np.stack([r.normal(0, math.sqrt(Tt), (9, 2)) if Tt > 0
                          else np.zeros((9, 2)) for r in rngs])
        x = x + dx + noise
        if observer in ("gated_common", "ungated_common", "deadband20",
                        "wiener", "windowed"):
            est = (x[:, 1:, :] - A[None, 1:, :]).mean(axis=1) + np.stack(
                [r.normal(0, obs_sigma, 2) for r in rngs])  # (n,2)
            if observer == "gated_common":
                act = np.linalg.norm(est, axis=1) > 0.08
                abstain += int((~act).sum()); total_obs += act.size
                corr = np.where(act[:, None], 0.5 * est, 0.0)
            elif observer == "deadband20":
                act = np.linalg.norm(est, axis=1) > 0.20
                abstain += int((~act).sum()); total_obs += act.size
                corr = np.where(act[:, None], 0.5 * est, 0.0)
            elif observer == "wiener":
                e2 = (est ** 2).sum(axis=1, keepdims=True)
                corr = 0.5 * (e2 / (e2 + 2 * obs_sigma ** 2)) * est
            elif observer == "windowed":
                est_hist.append(est)
                if len(est_hist) >= 8:
                    mean_est = np.mean(est_hist[-8:], axis=0)
                    act = np.linalg.norm(mean_est, axis=1) > 0.08
                    abstain += int((~act).sum()); total_obs += act.size
                    corr = np.where(act[:, None], 0.5 * mean_est, 0.0)
                else:
                    corr = np.zeros_like(est)
            else:
                corr = 0.5 * est
            x[:, 1:, :] -= corr[:, None, :]
        if membrane:
            rad = np.linalg.norm(x, axis=2, keepdims=True)
            over = rad > R_MEMB
            x = np.where(over, x * (R_MEMB / np.maximum(rad, 1e-12)), x)
        max_r = max(max_r, float(np.linalg.norm(x, axis=2).max()))
        if t >= steps - 60:
            radial_hist.append(np.linalg.norm(x[:, 1:], axis=2))
    err = np.linalg.norm(x - A[None], axis=2)
    gmeans = np.stack([x[:, g, :].mean(axis=1) for g in groups], axis=1)
    spread = gmeans.std(axis=1).mean(axis=1)
    rh = np.stack(radial_hist)
    rh = rh - rh.mean(axis=0, keepdims=True)
    denom = np.sqrt((rh ** 2).mean(axis=0)) + 1e-12
    coh = float(np.abs((rh / denom).mean(axis=2)).mean())
    return {"err": float(err.mean()), "centre_err": float(err[:, 0].mean()),
            "ring_err": float(err[:, 1:].mean()), "spread": float(spread.mean()),
            "max_r": max_r, "coherence": coh, "final": x,
            "node1_err": float(err[:, 1].mean()),
            "abstention": (abstain / total_obs) if total_obs else None}

def run_set(seeds):
    out, claims = {}, {}
    adj = simulate3(seeds)
    unp = simulate3(seeds, config="unpaired", coupling="none")
    # collision arms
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
    # centre gated observer
    gated = simulate3(seeds, observer="gated_common")
    ungated = simulate3(seeds, observer="ungated_common")
    hub = simulate3(seeds, hub=True)
    out["centre_observer"] = {"adj_ring": adj["ring_err"], "gated_ring": gated["ring_err"],
                              "ungated_ring": ungated["ring_err"], "hub_ring": hub["ring_err"],
                              "gated_abstention": gated["abstention"],
                              "centre_err": gated["centre_err"]}
    claims["C1"] = (gated["ring_err"] < adj["ring_err"]
                    and gated["ring_err"] < 0.85 * hub["ring_err"])
    claims["C2"] = ungated["ring_err"] > gated["ring_err"]
    # temperature capture sweep
    grid = [0.0, 0.002, 0.005, 0.01, 0.02, 0.04]
    ann, const = {}, {}
    for T in grid:
        ann[T] = simulate3(seeds, T=T, capture2=True, displaced_offset=True,
                           anneal=True)["err"]
        const[T] = simulate3(seeds, T=T, capture2=True,
                             displaced_offset=True)["err"]
    hot = simulate3(seeds, T=0.09, capture2=True, displaced_offset=True)["err"]
    best_T = min((T for T in grid if T > 0), key=lambda T: ann[T])
    out["temperature"] = {"annealed": {str(k): v for k, v in ann.items()},
                          "constant": {str(k): v for k, v in const.items()},
                          "hot_const_0.09": hot, "best_T": best_T}
    claims["T1"] = ann[best_T] < 0.90 * ann[0.0] and best_T < max(grid)
    claims["T2"] = ann[best_T] < const[best_T]
    claims["T3"] = hot > 2 * ann[best_T]
    # ripple frequency band
    omegas = [0.05, 0.15, 0.35, 0.7, 1.2]
    rip = {w: simulate3(seeds, ripple=0.15, omega=w) for w in omegas}
    norip = simulate3(seeds, ripple=0.0)
    out["ripple_band"] = {str(w): {"coherence": rip[w]["coherence"],
                                   "err": rip[w]["err"]} for w in omegas}
    out["ripple_band"]["none_coherence"] = norip["coherence"]
    claims["F1"] = (rip[0.35]["coherence"] > norip["coherence"] + 0.20
                    and rip[0.35]["coherence"] > rip[1.2]["coherence"] + 0.10)
    claims["F2"] = rip[0.05]["err"] > rip[0.35]["err"]
    # best config
    best = simulate3(seeds, coupling="repair", observer="gated_common")
    c_best = simulate3(seeds, coupling="repair", observer="gated_common", **col)
    out["best"] = {"err": best["err"], "adj_err": adj["err"],
                   "spread": best["spread"], "max_r": best["max_r"],
                   "collision_node1": c_best["node1_err"]}
    claims["B1"] = (best["err"] < 0.90 * adj["err"] and best["spread"] > 0.50
                    and best["max_r"] <= R_MEMB + 1e-9)
    claims["B2"] = c_best["node1_err"] < 0.80 * c_unp["node1_err"]
    return out, claims

if __name__ == "__main__":
    sets = {"A": list(range(2026126701, 2026126829)),
            "B": list(range(2026127701, 2026127829))}
    results = {}
    for name, seeds in sets.items():
        out, claims = run_set(seeds)
        results[name] = {"metrics": out, "claims": claims,
                         "score": f"{sum(claims.values())}/{len(claims)}"}
        print(name, results[name]["score"],
              {k: v for k, v in claims.items() if not v} or "all pass")
    with open("results_v3.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
