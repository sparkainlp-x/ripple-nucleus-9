# Preregistration V2 — Ripple Nucleus 9 (frozen before V2 code)
V1 kept: 7/12 both sets, FAILs H5 H7 H8 H10 H12. Diagnosis: opposite couples
pull partners through the centre (identity melt); linear pinning has no barrier
so noise cannot help; common-mode impulse gives pairs nothing to pull against.
Fresh disjoint seeds: A 2026124701..4828, B 2026125701..5828 (128 each).

New partitions: adjacent pairs [[1,2],[3,4],[5,6],[7,8],[0]],
adjacent triples [[0,1,2],[3,4,5],[6,7,8]] (ring triples + centre variant
[[1,2,3],[4,5,6],[7,8,0]]), adjacent quads [[1,2,3,4],[5,6,7,8],[0]].
Capture basin mode: strong pinning beta=0.25 inside capture radius 0.45 of
anchor, weak beta=0.005 outside (barrier). Displaced start outside capture.

Claims:
V1 Adjacent pairs preserve identity: anchor err < 0.70 x opposite pairs err.
V2 Adjacent pairs still crystallize: pair distance (adjacent partners)
   < unpaired adjacent distance.
V3 Adjacent triples diversity > all9 spread + 0.05 and err < opposite triples err.
V4 Single-node collision: impulse on node 1 only, adjacent-pairs recovery
   err (node1, 50 steps) < 0.80 x unpaired node1 err.
V5 Temperature window in capture basin: displaced start, err T=0.005 < T=0 err
   AND err T=0.09 > 2x err T=0.005.
V6 Stronger ripple gamma=0.15: coherence > no-ripple + 0.20.
V7 Ungated observer stronger write (0.6) on adjacent pairs:
   err > 1.30 x read-only; gated (deadband 0.15) err < ungated.
V8 Hub + adjacent pairs: ring err < adjacent pairs ring err.
