#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from audit_v3 import simulate3

SEEDS = list(range(2026128701, 2026128717))

def test_membrane_exact():
    r = simulate3(SEEDS, T=0.25, coupling="repair", observer="gated_common")
    assert r["max_r"] <= 1.6 + 1e-9

def test_repair_beats_wrong_deterministic():
    col = dict(steps=200, impulse_at=150, impulse_node=1, T=0.0)
    rep = simulate3(SEEDS, coupling="repair", **col)
    wrong = simulate3(SEEDS, coupling="wrong", **col)
    assert rep["node1_err"] < wrong["node1_err"]

def test_no_observer_no_coupling_finite():
    r = simulate3(SEEDS, config="unpaired", coupling="none")
    assert np.isfinite(r["err"]) and r["err"] > 0

def test_anneal_cools():
    hot = simulate3(SEEDS, T=0.04, capture2=True, displaced_offset=True)
    ann = simulate3(SEEDS, T=0.04, capture2=True, displaced_offset=True, anneal=True)
    assert ann["err"] < hot["err"]
