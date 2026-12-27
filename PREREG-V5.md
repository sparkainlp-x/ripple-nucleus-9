# Preregistration V5 — Ripple Nucleus 9 consolidation (frozen before V5 code)

V3 11/12+11/12 (C2 FAIL), V4 6/8+6/8 (W3 windowed, W4 deadband20 FAIL;
Wiener shrinkage W1/W2 PASS) kept untouched. V5 consolidates only mechanisms
that passed: adjacent pairs + partner-to-anchor repair + Wiener-shrunk
common-mode centre observer (degraded sigma_obs=0.15 in best config) +
membrane. Classical toy only. Fresh disjoint seeds:
A 2026132701..2828, B 2026133701..3828 (128 each). Bars frozen.
Stopping rule: V5 is the last make-100% version; if not 10/10 both sets,
report honest ceiling, no V6 tuning.

Protocols identical to V3/V4 arms named in each claim.

## Claims (bars frozen)
R1 Repair node1 err < 0.80 x unpaired node1 err (collision protocol).
R2 Repair node1 err < mean-coupling adjacent-pairs node1 err.
R3 Wrong-anchor sham node1 err > 1.50 x repair node1 err.
W1 Wiener (sigma_obs=0.15) ring err < ungated (sigma_obs=0.15) ring err.
W2 Wiener (sigma_obs=0.15) ring err < adjacent-pairs ring err.
C1 Centre observer only, no hub tax: Wiener (sigma_obs=0.05) ring err
   < adjacent-pairs ring err AND < 0.85 x hub ring err.
T1 Annealed capture window: best annealed err (T>0 grid) < 0.90 x T=0 err,
   argmin interior.
F1 Ripple band: coherence(0.35) > coherence(none) + 0.20 and
   > coherence(1.2) + 0.10.
B1 Best config (repair + Wiener sigma_obs=0.15 + membrane):
   err < 0.90 x adjacent-pairs err, spread > 0.50, max_r <= 1.6 + 1e-9.
B2 Best config collision node1 err < 0.80 x unpaired node1 err.
