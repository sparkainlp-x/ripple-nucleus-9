# Preregistration — Ripple Nucleus 9 (frozen before code)

Classical toy only. "Couples" are abstract coupled pairs/groups, not electrons.
No physics, nucleus, quantum, or nature claim. Ripple = sinusoidal forcing label.
Temperature = noise level label. Observer = read/write-back mechanism label.

## System
9 nodes: 1 centre + 8 on a ring, state in R^2, distinct anchors.
Dynamics per step: Euclid attraction to group mean (alpha), pinning to own
anchor (beta), ripple forcing from centre (gamma, radial, phase by radius),
Gaussian noise sqrt(T), membrane boundary: hard radial clip at R (when on).

## Pairing partitions of 9 tested
- unpaired: 9x1
- pairs: 4 couples of 2 (opposite ring nodes) + centre solo
- quads: 2 groups of 4 + centre solo
- triples: 3 groups of 3 (centre in one triple)
- all9: 1 group of 9
- hub: pairs + centre coupled to all ring nodes

## Seeds
Two fresh disjoint seed sets, 128 seeds each. Set A: 2026122701..2026122828.
Set B: 2026123701..2026123828. Identical verdicts required to call a law;
per-set scores reported regardless. FAILs kept, bars unmoved.

## Claims (bars frozen)
H1 Pairs crystallize tighter: within-pair mean distance, pairs config,
   < 0.70 x unpaired config's same opposite-pair distance, T=0.01.
H2 Bigger groups melt diversity: group-mean spread, quads < pairs spread.
H3 All-9 collapses diversity: all9 spread < 0.25 x pairs spread.
H4 Triples keep centre steadier: centre displacement from anchor,
   triples < pairs (centre solo), T=0.01.
H5 Temperature window (noise key): starting displaced from anchors,
   final anchor error at T=0.01 < T=0 error (noise helps settle)
   AND error at T=0.25 > 2x error at T=0.01 (heat destroys).
H6 Membrane contains: with membrane on, max radius over all steps/seeds
   <= R + 1e-9 exactly; with membrane off at T=0.25, max radius > R.
H7 Ripple synchronizes: phase coherence of radial oscillation with ripple
   forcing > coherence without forcing + 0.20.
H8 Collision recovery: after impulse displacement at mid-run, pairs config
   recovers anchor error < 0.80 x unpaired recovery error 50 steps later.
H9 Observer read-only: state trajectory diff vs no-observer = 0.0 exactly.
H10 Ungated write-back harms: observer writing its noisy estimate back
    every step raises final anchor error > 1.30 x read-only.
H11 Gated observer safer: deadband-gated write-back final error
    < ungated error, and abstention rate > 0.50.
H12 Hub centre calms ring: hub config ring-node anchor error
    < pairs config ring error, T=0.01.
