# Preregistration V3 — Ripple Nucleus 9 make-100% (frozen before V3 code)

V1 7/12+7/12, V2 6/8+5/8 kept untouched, FAILs stand. Classical toy only,
abstract pairs, no electron/physics/nucleus claim. Fresh disjoint seeds:
A 2026126701..6828, B 2026127701..7828 (128 each). Bars below frozen.

## Mechanisms attacked (from V1/V2 laws)
1. Partner-to-anchor repair coupling: in adjacent pairs, partner j pulls node
   i toward i's OWN anchor (not pair mean), strength rho=0.18 (same budget as
   mean-coupling alpha=0.18), gated by partner health
   h_j = exp(-|x_j-A_j|^2/(2*0.3^2)). Sham: partner pulls toward partner's
   anchor instead (wrong identity), same budget/health.
2. Centre as gated observer only: no hub coupling. Centre estimates ring
   common-mode displacement mean_ring(x-A) with observer noise sigma=0.05 and
   subtracts 0.5*estimate from ring nodes, only when |estimate| > 0.08
   (gated) vs always (ungated). Centre itself solo-pinned, writes nothing else.
3. Capture-basin temperature sweep, deeper barrier: pinning beta=0.25 inside
   capture radius 0.45 of anchor, beta=0.001 outside. Displaced start
   x = A + (0.6, 0) (outside capture). Adjacent pairs, 300 steps.
   Annealed schedule: temperature T for first 150 steps, then T=0 settle.
   Grid T in {0, 0.002, 0.005, 0.01, 0.02, 0.04}; constant-T arms same grid
   plus hot constant T=0.09.
4. Ripple frequency band: gamma=0.15, omega in {0.05, 0.15, 0.35, 0.7, 1.2},
   coherence as V1/V2 (radial oscillation, last 60 steps), T=0.01.
5. Best config combined: adjacent pairs + repair coupling + gated common-mode
   observer + membrane on. T=0.01.

Collision protocol as V2: impulse node 1 += (0.8, 0.8) at step 150 of 200,
node1 anchor error at end. All other runs 300 steps, T=0.01 unless stated.
Membrane R=1.6 on unless stated. Alpha=0.18, beta=0.06 base as V1/V2.

## Claims (bars frozen)
R1 Repair recovery: repair-coupling node1 err < 0.80 x unpaired node1 err.
R2 Repair beats mean at equal budget: repair node1 err < mean-coupling
   adjacent-pairs node1 err.
R3 Identity bound: wrong-anchor sham node1 err > 1.50 x repair node1 err.
C1 Gated centre observer helps, no hub tax: ring err with gated common-mode
   observer < adjacent-pairs ring err AND < 0.85 x hub ring err.
C2 Gate matters: ungated common-mode observer ring err > gated ring err.
T1 Annealed temperature window: best annealed err over T>0 grid
   < 0.90 x annealed T=0 err, and argmin T is interior (not grid max).
T2 Cooling matters: best annealed err < constant-T err at same T.
T3 Heat destroys: constant T=0.09 err > 2 x best annealed err.
F1 Entrainment band: coherence(omega=0.35) > coherence(no ripple) + 0.20
   AND coherence(0.35) > coherence(1.2) + 0.10.
F2 Low-frequency tax: anchor err(omega=0.05) > err(omega=0.35).
B1 Best config: err < 0.90 x adjacent-pairs err, spread > 0.50,
   max radius <= 1.6 + 1e-9.
B2 Best config collision: node1 err < 0.80 x unpaired node1 err.
