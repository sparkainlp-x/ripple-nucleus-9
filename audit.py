#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Ripple Nucleus 9 - classical toy. Abstract pairs, no electron/physics claim."""
import json, math
import numpy as np

R_MEMB = 1.6
ALPHA, BETA = 0.18, 0.06

def anchors():
    a = np.zeros((9, 2))
    for i in range(8):
        th = 2 * math.pi * i / 8
        a[i + 1] = [math.cos(th), math.sin(th)]
    return a  # node0 centre, 1..8 ring

PARTITIONS = {
    "unpaired": [[i] for i in range(9)],
    "pairs": [[1, 5], [2, 6], [3, 7], [4, 8], [0]],
    "quads": [[1, 3, 5, 7], [2, 4, 6, 8], [0]],
    "triples": [[0, 1, 5], [2, 4, 6], [3, 7, 8]],
    "all9": [list(range(9))],
    "hub": [[1, 5], [2, 6], [3, 7], [4, 8], [0]],  # + centre coupling flag
}

EXTRA_PARTITIONS = {
    "adj_pairs": [[1, 2], [3, 4], [5, 6], [7, 8], [0]],
    "adj_triples": [[1, 2, 3], [4, 5, 6], [7, 8, 0]],
    "adj_quads": [[1, 2, 3, 4], [5, 6, 7, 8], [0]],
}
PARTITIONS.update(EXTRA_PARTITIONS)

def simulate(seeds, config="pairs", T=0.01, steps=300, membrane=True,
             ripple=0.0, displaced=False, impulse_at=None,
             observer=None, gate=0.15, hub=False, impulse_node=None,
             capture=False, obs_gain=0.30):
    """Vectorized over seeds. Returns dict of metrics + final states."""
    rngs = [np.random.default_rng(s) for s in seeds]
    n = len(seeds)
    A = anchors()
    x = np.tile(A, (n, 1, 1)).astype(float)
    if displaced:
        # start in wrong basin: rotated anchors + offset
        rot = np.array([[0.0, -1.0], [1.0, 0.0]])
        x = x @ rot.T + 0.35
    groups = PARTITIONS[config]
    max_r = 0.0
    radial_hist = []
    abstain = total_obs = 0
    for t in range(steps):
        if impulse_at is not None and t == impulse_at:
            if impulse_node is None:
                x = x + 0.8  # collision impulse, all nodes
            else:
                x[:, impulse_node, :] += 0.8
        dx = np.zeros_like(x)
        for g in groups:
            if len(g) > 1:
                mean = x[:, g, :].mean(axis=1, keepdims=True)
                dx[:, g, :] += ALPHA * (mean - x[:, g, :])
        if hub or config == "hub":
            dx[:, 1:, :] += 0.10 * (x[:, [0], :] - x[:, 1:, :])
            dx[:, 0, :] += 0.10 * (x[:, 1:, :].mean(axis=1) - x[:, 0, :])
        if capture:
            d = np.linalg.norm(A[None] - x, axis=2, keepdims=True)
            beta = np.where(d < 0.45, 0.25, 0.005)
            dx += beta * (A[None] - x)
        else:
            dx += BETA * (A[None] - x)
        if ripple > 0:
            r = np.linalg.norm(A, axis=1)  # centre 0, ring 1
            phase = np.sin(0.35 * t - 2.0 * r)
            dirs = np.zeros_like(A); dirs[1:] = A[1:]
            dx += ripple * phase[None, :, None] * dirs[None]
        noise = np.stack([r.normal(0, math.sqrt(T), (9, 2)) if T > 0
                          else np.zeros((9, 2)) for r in rngs])
        x = x + dx + noise
        if observer in ("ungated", "gated"):
            # observer estimates centre+ring mean with noise, writes back
            est = x.mean(axis=1, keepdims=True) + np.stack(
                [r.normal(0, 0.25, (1, 2)) for r in rngs])
            corr = obs_gain * (est - x)
            if observer == "gated":
                mag = np.linalg.norm(corr, axis=2, keepdims=True)
                act = mag > gate
                abstain += int((~act).sum()); total_obs += act.size
                corr = corr * act
            x = x + corr
        if membrane:
            rad = np.linalg.norm(x, axis=2, keepdims=True)
            over = rad > R_MEMB
            x = np.where(over, x * (R_MEMB / np.maximum(rad, 1e-12)), x)
        max_r = max(max_r, float(np.linalg.norm(x, axis=2).max()))
        if t >= steps - 60:
            radial_hist.append(np.linalg.norm(x[:, 1:], axis=2))  # (n,8)
    err = np.linalg.norm(x - A[None], axis=2)  # (n,9)
    # opposite-pair distance
    pair_d = np.mean([np.linalg.norm(x[:, i] - x[:, i + 4], axis=1)
                      for i in range(1, 5)], axis=0)
    # group-mean spread (diversity)
    gmeans = np.stack([x[:, g, :].mean(axis=1) for g in groups], axis=1)
    spread = gmeans.std(axis=1).mean(axis=1)
    # ripple coherence: correlation of radial oscillation across ring nodes
    rh = np.stack(radial_hist)  # (60,n,8)
    rh = rh - rh.mean(axis=0, keepdims=True)
    denom = np.sqrt((rh ** 2).mean(axis=0)) + 1e-12
    coh = float(np.abs((rh / denom).mean(axis=2)).mean())
    return {
        "err": float(err.mean()), "centre_err": float(err[:, 0].mean()),
        "ring_err": float(err[:, 1:].mean()),
        "pair_d": float(pair_d.mean()), "spread": float(spread.mean()),
        "max_r": max_r, "coherence": coh, "final": x,
        "abstention": (abstain / total_obs) if total_obs else None,
        "node1_err": float(err[:, 1].mean()),
        "adj_d": float(np.mean([np.linalg.norm(x[:, i] - x[:, i + 1], axis=1)
                                 for i in (1, 3, 5, 7)], axis=0).mean()),
    }

def run_set(seeds):
    out, claims = {}, {}
    base = {c: simulate(seeds, config=c) for c in
            ["unpaired", "pairs", "quads", "triples", "all9", "hub"]}
    for c, r in base.items():
        out[c] = {k: r[k] for k in ("err", "centre_err", "ring_err",
                                    "pair_d", "spread", "max_r")}
    claims["H1"] = base["pairs"]["pair_d"] < 0.70 * base["unpaired"]["pair_d"]
    claims["H2"] = base["quads"]["spread"] < base["pairs"]["spread"]
    claims["H3"] = base["all9"]["spread"] < 0.25 * base["pairs"]["spread"]
    claims["H4"] = base["triples"]["centre_err"] < base["pairs"]["centre_err"]
    # temperature window, displaced start
    t0 = simulate(seeds, T=0.0, displaced=True)
    t1 = simulate(seeds, T=0.01, displaced=True)
    t2 = simulate(seeds, T=0.25, displaced=True)
    out["temp"] = {"T0": t0["err"], "T0.01": t1["err"], "T0.25": t2["err"]}
    claims["H5"] = (t1["err"] < t0["err"]) and (t2["err"] > 2 * t1["err"])
    # membrane
    memb = simulate(seeds, T=0.25, membrane=True)
    free = simulate(seeds, T=0.25, membrane=False)
    out["membrane"] = {"on_max_r": memb["max_r"], "off_max_r": free["max_r"]}
    claims["H6"] = memb["max_r"] <= R_MEMB + 1e-9 and free["max_r"] > R_MEMB
    # ripple
    rip = simulate(seeds, ripple=0.05)
    norip = simulate(seeds, ripple=0.0)
    out["ripple"] = {"coh_on": rip["coherence"], "coh_off": norip["coherence"]}
    claims["H7"] = rip["coherence"] > norip["coherence"] + 0.20
    # collision recovery: error 50 steps after impulse
    cp = simulate(seeds, config="pairs", steps=200, impulse_at=150)
    cu = simulate(seeds, config="unpaired", steps=200, impulse_at=150)
    out["collision"] = {"pairs_err": cp["err"], "unpaired_err": cu["err"]}
    claims["H8"] = cp["err"] < 0.80 * cu["err"]
    # observer
    ro = simulate(seeds, observer=None)
    ro2 = simulate(seeds, observer="readonly")
    diff = float(np.abs(ro["final"] - ro2["final"]).max())
    ung = simulate(seeds, observer="ungated")
    gat = simulate(seeds, observer="gated")
    out["observer"] = {"readonly_diff": diff, "ro_err": ro["err"],
                       "ungated_err": ung["err"], "gated_err": gat["err"],
                       "abstention": gat["abstention"]}
    claims["H9"] = diff == 0.0
    claims["H10"] = ung["err"] > 1.30 * ro["err"]
    claims["H11"] = gat["err"] < ung["err"] and gat["abstention"] > 0.50
    claims["H12"] = base["hub"]["ring_err"] < base["pairs"]["ring_err"]
    return out, claims

if __name__ == "__main__":
    sets = {"A": list(range(2026122701, 2026122829)),
            "B": list(range(2026123701, 2026123829))}
    results = {}
    for name, seeds in sets.items():
        out, claims = run_set(seeds)
        results[name] = {"metrics": out, "claims": claims,
                         "score": f"{sum(claims.values())}/{len(claims)}"}
        print(name, results[name]["score"],
              {k: v for k, v in claims.items() if not v} or "all pass")
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
