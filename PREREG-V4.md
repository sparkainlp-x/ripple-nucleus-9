# Preregistration V4 — Ripple Nucleus 9 (frozen before V4 code)

V3 kept: 11/12 + 11/12, FAIL C2 both sets (ungated common-mode observer
0.3732/0.3711 vs gated 0.3735/0.3718 — at observer noise sigma=0.05 the
estimate is accurate enough that deadband abstention buys nothing).
Diagnosis: gate value depends on observer quality. V4 degrades the observer
to sigma_obs=0.15 and tests confidence mechanisms from previous work:
Wiener shrinkage (correction scaled by signal/(signal+noise)) and windowed
confidence (K=8 estimate averaging, cf. moving-mirror E3), plus a wider
deadband. Classical toy only. Fresh disjoint seeds:
A 2026130701..0828, B 2026131701..1828 (128 each). Bars frozen.

Observer variants (adjacent pairs, centre gated-observer-only, no hub,
common-mode estimate as V3, sigma_obs=0.15, correction base gain 0.5):
- ungated: corr = 0.5 * est every step.
- deadband20: corr = 0.5 * est only when |est| > 0.20.
- wiener: corr = 0.5 * s * est, s = |est|^2 / (|est|^2 + 2*sigma_obs^2).
- windowed: corr = 0.5 * mean(last 8 estimates), only when
  |mean(last 8)| > 0.08, after 8-step warmup.
Replication arms identical to V3 protocols (repair collision, annealed
capture temperature grid, ripple omega band, best config).

## Claims (bars frozen)
W1 Wiener beats ungated under degraded observer: ring err wiener < ungated.
W2 Wiener still helps vs no observer: ring err wiener < adjacent-pairs ring err.
W3 Windowed confidence beats ungated: ring err windowed < ungated.
W4 Wider deadband beats ungated: ring err deadband20 < ungated.
R1 Repair recovery replicates: repair node1 err < 0.80 x unpaired node1 err.
T1 Annealed window replicates: best annealed err (T>0 grid) < 0.90 x T=0 err,
   argmin interior.
F1 Ripple band replicates: coherence(0.35) > coherence(none) + 0.20 and
   > coherence(1.2) + 0.10.
B1 Best config replicates: err < 0.90 x adjacent-pairs err, spread > 0.50,
   max radius <= 1.6 + 1e-9. (Best config observer stays V3 gated sigma=0.05.)
