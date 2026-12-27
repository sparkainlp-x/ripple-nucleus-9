# Ripple Nucleus 9 — classical toy simulation

Jean's idea: a new ripple nucleus, total 9 = 1 centre + 8 around, couples in
different partitions, Euclid attraction, membrane around it, collisions at
different temperatures, an observer with noise feeding the nuclei.
**Classical toy only. Couples are abstract pairs/groups, not electrons.
No physics, nucleus, quantum, or nature claim.**
Preregistrations frozen before code (PREREG.md, PREREG-V2.md), fresh disjoint
seed sets 128/set, FAILs kept, bars unmoved. Tests 6/6.

## Scores
- V1: **7/12 + 7/12**, identical verdicts. FAILs H5, H7, H8, H10, H12.
- V2: **6/8 + 5/8**. FAILs V4, V8 both sets; V5 set B only.

## Partitions of 9 measured (anchor error / diversity spread, set A)
| Config | Err | Spread | Reading |
|---|---|---|---|
| unpaired 9x1 | 0.365 | 0.699 | identity best, no coupling |
| adjacent pairs 4x2+centre | 0.385 | 0.616 | crystallizes, identity kept |
| opposite pairs 4x2+centre | 0.747 | 0.191 | tight pair (0.545 vs 1.999) but melts identity |
| adjacent triples 3x3 | 0.465 | 0.536 | middle ground |
| opposite triples 3x3 | 0.691 | 0.219 | centre steadier (0.250 vs solo 0.363), ring melts |
| adjacent quads 2x4+centre | 0.549 | 0.384 | more melt |
| opposite quads 2x4+centre | 0.737 | 0.147 | strong melt |
| all-9 1x9 | 0.717 | 0.000 | diversity collapsed exactly |

Law 1: **who you couple to matters more than coupling strength.** Adjacent
couples crystallize (partner distance 0.314 vs unpaired 0.883) at small
identity cost; opposite couples pull partners through the centre and melt
both. Bigger groups melt diversity monotonically: pairs > triples > quads > all-9.

## Centre role
Solo centre err 0.363; in a triple 0.250; all-9 0.222 — grouping steadies the
centre by taxing the ring. Hub coupling (centre to all ring) FAILs both
versions: ring err 0.853 vs pairs 0.795 (V1), 0.678 vs adjacent 0.389 (V2).
Law 2: **the centre is a tax collector, not a calmer** — coupling everything
through it drags the ring toward the middle.

## Temperature / collisions
V1 linear pinning: noise only harms (T0 err 0.667, T0.01 0.747, T0.25 1.260)
— H5 FAIL kept; no barrier, no noise key. V2 capture basin (strong pinning
inside radius 0.45, weak outside): T0 0.322, T0.005 0.316 set A but 0.325
set B — V5 splits, **temperature window not established**, only heat
destruction is solid (T0.09 err 1.23-1.25, ~4x). Collision recovery FAILs
both versions: common-mode impulse pairs 0.735 vs unpaired 0.365 (V1);
single-node impulse adjacent pairs node1 0.413 vs unpaired 0.371 (V2) —
partner attraction drags the hit node toward the pair mean, not its anchor.
Law 3: **coupling is not repair.** Recovery needs anchor pinning, not partners.

## Membrane, ripple, observer
- Membrane exact: max radius 1.600000 with membrane on vs 6.65 off at
  T=0.25 (H6 PASS). The boundary contains, it does not heal.
- Ripple: weak forcing coherence 0.371 vs 0.270 (H7 FAIL, bar +0.20);
  stronger gamma=0.15 coherence 0.771 vs 0.331 (V6 PASS). Ripple must be
  strong enough to entrain, then it synchronizes the ring.
- Observer read-only diff = **0.0 exactly** (H9). Ungated write-back harms:
  err 0.879 vs 0.747 read-only (H10 FAIL on 1.30x bar at gain 0.3; at gain
  0.6 on adjacent pairs 1.029 vs 0.385 = 2.67x, V7 PASS). Gated write-back
  always less harmful than ungated (0.828 vs 0.879; 1.008 vs 1.029) with
  abstention 0.73 (V1) / 0.33 (V2 stronger gain) — H11 PASS.
Law 4: **observer advises, never holds authority** — same law as epsilon/door,
now inside the nucleus: read-only free, write-back taxed, gate reduces tax,
never removes it.

## Honest limits
Toy parameters chosen by us (alpha 0.18, beta 0.06, R 1.6); anchor geometry
is a ring by construction, so adjacency advantage partly reflects that
choice. Temperature window unproven (V5 split). No external replication.
Next falsifiable: capture-basin temperature sweep finer T grid fresh seeds;
partner-to-anchor repair coupling (partner pulls toward your anchor, not
mean); ripple frequency sweep for entrainment band; centre as gated
observer only.

## Make-100% V3-V5 (2026-12-27, preregs frozen, fresh seeds)
- V3 **11/12 + 11/12**, FAIL C2 both sets. Repair coupling, gated centre
  common-mode observer, annealed capture temperature sweep, ripple frequency
  band, best config. Seeds A 2026126701.., B 2026127701...
- V4 **6/8 + 6/8**, FAILs W3 windowed, W4 deadband20 both sets; Wiener
  shrinkage W1/W2 PASS under degraded observer sigma_obs=0.15.
  Seeds A 2026130701.., B 2026131701...
- V5 **10/10 + 10/10, 100% both sets.** Consolidation of passed mechanisms
  only. Seeds A 2026132701.., B 2026133701... Tests 10/10
  (test_audit.py 6 + test_audit_v3.py 4, run directly, no pytest on box).

### Laws added
5. **Repair is partner-to-anchor, identity-bound.** Health-gated partner pull
   toward your OWN anchor at equal budget (rho=alpha=0.18): collision node1
   err 0.206/0.202 (V3) vs unpaired 0.344/0.330, mean-coupling 0.382/0.374,
   wrong-anchor sham 0.433/0.429 (>1.5x repair). V5 replicates
   0.214/0.226 vs 0.349/0.373. Coupling to the mean drags; coupling to the
   labelled home repairs.
6. **Centre as observer only beats centre as hub.** Common-mode estimate
   subtraction: gated ring err 0.373/0.372 vs adjacent pairs 0.399/0.406 vs
   hub 0.695/0.696. No hub tax when centre only advises.
7. **Gate value depends on observer quality.** At sigma_obs=0.05 ungated
   beats deadband gate by 0.0003 (C2 FAIL kept, abstention 47% buys nothing).
   At sigma_obs=0.15 Wiener shrinkage wins (0.390/0.390 vs ungated
   0.394/0.394, vs no observer 0.393/0.397); windowed K=8 estimate FAILs
   (0.407/0.408, stale correction harms — common mode decorrelates faster
   than the window); wider deadband 0.20 FAILs (0.395/0.394).
   Confidence must be instantaneous shrinkage, not abstention or memory,
   when the signal itself moves.
8. **Temperature window established, with cooling.** Deeper capture barrier
   (beta_out=0.001, displaced 0.6 outside radius 0.45), annealed schedule
   (warm 150 steps, cool 150): err T0 0.425, T0.002 0.361/0.366,
   **T0.005 0.295/0.281 optimum interior**, T0.01 0.356/0.358,
   T0.02 0.640/0.624, T0.04 0.930/0.916. Annealed beats constant at same T
   (0.295 vs 0.310); constant hot T0.09 err 1.33 (>2x best). V4/V5 replicate
   optimum T=0.005 every set. Heat opens the basin, cooling keeps the home.
9. **Ripple entrainment band.** gamma=0.15 coherence: none 0.329/0.328,
   omega0.05 0.722/0.719, **omega0.15 0.876/0.876 peak**, omega0.35
   0.770/0.769, omega0.7 0.612/0.614, omega1.2 0.483/0.481. Error tax:
   omega0.05 err 0.581, omega0.15 err 0.932 (resonance tax peak),
   omega0.35 err 0.411. Entrainment strongest where identity tax is worst;
   omega=0.35 is the usable band edge.
10. **Best config combined:** adjacent pairs + repair + Wiener observer
    (sigma_obs=0.15 degraded) + membrane: err 0.234/0.233 vs adjacent pairs
    0.388/0.394, spread 0.603/0.601 kept, max_r 1.6000000000000005
    (within 1e-9 of R), collision node1 0.213/0.225 vs unpaired
    0.349/0.373.

Honest limits unchanged: toy parameters ours, ring geometry by construction,
repair coupling assumes partner knows your anchor label (authority question
is exactly why wrong-anchor sham matters), no external replication.
Next falsifiable: repair with noisy/stale anchor labels; Wiener observer
under common-mode drift; anneal schedule shape (linear vs step cooling);
omega0.15 resonance tax mechanism; external replication withheld seeds.
