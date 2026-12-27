# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from audit import simulate, anchors, PARTITIONS, R_MEMB

def test_nine_nodes_centre_plus_eight():
    a = anchors(); assert a.shape == (9, 2)
    assert np.allclose(a[0], [0, 0])
    assert np.allclose(np.linalg.norm(a[1:], axis=1), 1.0)

def test_partitions_cover_nine():
    for name, groups in PARTITIONS.items():
        flat = sorted(i for g in groups for i in g)
        assert flat == list(range(9)), name

def test_membrane_exact():
    r = simulate([1, 2, 3], T=0.25, membrane=True)
    assert r["max_r"] <= R_MEMB + 1e-9

def test_readonly_observer_diff_zero():
    a = simulate([7, 8], observer=None)
    b = simulate([7, 8], observer="readonly")
    assert np.abs(a["final"] - b["final"]).max() == 0.0

def test_deterministic_same_seed():
    a = simulate([42], T=0.01); b = simulate([42], T=0.01)
    assert np.allclose(a["final"], b["final"])

def test_all9_spread_zero():
    assert simulate([3, 4], config="all9")["spread"] == 0.0
