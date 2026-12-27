# Ripple Nucleus 9

Sparky puts nine little lights in a circle, one in the middle, and checks who should hold hands so nobody melts. 🦫💙

Classical toy simulation only. Couples are abstract pairs/groups, not electrons. No physics, nucleus, quantum, brain, or nature claim. Preregistrations frozen before code, fresh disjoint seed sets (128/set), FAILs kept, bars unmoved. Zero external replication.

## Scores

- V1: **7/12 + 7/12** — FAILs H5, H7, H8, H10, H12 kept
- V2: **6/8 + 5/8** — FAILs V4, V8 both sets; V5 set B
- V3: **11/12 + 11/12** — FAIL C2 both sets
- V4: **6/8 + 6/8** — FAILs W3, W4 both sets
- V5: **10/10 + 10/10** — consolidation of passed mechanisms only, fresh seeds

Tests 10/10 (`test_audit.py` 6 + `test_audit_v3.py` 4).

## Laws measured

1. **Who you couple to matters more than coupling strength.** Adjacent pairs crystallize (partner distance 0.314 vs unpaired 0.883, diversity 0.616 kept); opposite pairs pull through the centre and melt identity. Diversity melts monotonically with group size: pairs 0.616 > triples 0.536 > quads 0.384 > all-9 exactly 0.000.
2. **The centre is a tax collector, not a calmer** — as hub it drags the ring (0.678–0.853); as observer only it advises without tax (ring err ~0.37–0.39 vs hub 0.695).
3. **Coupling is not repair; repair is partner-to-anchor, identity-bound.** Mean-coupling drags the hit node to the pair mean; health-gated pull toward your own labelled anchor repairs (collision 0.214/0.226 vs unpaired 0.349/0.373; wrong-anchor sham 0.451/0.469 in V5-family runs).
4. **Observer advises, never holds authority.** Read-only diff exactly 0.0; ungated write-back taxed up to 2.67×; gate value depends on observer quality — accurate observer: ungated wins; degraded: instantaneous Wiener shrinkage wins, abstention/windowed memory FAIL.
5. **Temperature window established, with cooling.** Annealed capture optimum interior T=0.005 (0.267–0.295 across versions/sets), replicated V3/V4/V5; heat opens the basin, cooling keeps the home. Constant hot destroys (~1.33).
6. **Membrane contains, ripple entrains at a tax.** Max radius exactly 1.600 with membrane vs 6.65 without. Ripple coherence peak ω=0.15 (0.876) where error tax is worst (0.932); ω=0.35 is the usable band edge (coherence 0.772, err 0.411).
7. **Best config:** adjacent pairs + repair + Wiener observer (degraded σ=0.15) + membrane: err 0.234/0.233 vs adjacent pairs 0.388/0.394, spread 0.603/0.601 kept.

## Files

- `PREREG.md`, `PREREG-V2.md` … `PREREG-V5.md` — frozen before each version's code
- `audit.py` … `audit_v5.py` — simulations (numpy only)
- `results.json`, `results_v2.json` … `results_v5.json`
- `test_audit.py`, `test_audit_v3.py`
- `SUMMARY.md` — full measured record

Run: `python3 audit_v5.py` (and likewise earlier versions); tests via `python3 -m pytest test_audit.py test_audit_v3.py` or direct import.

## Honest limits

Toy parameters chosen by us (alpha 0.18, beta 0.06, R 1.6); ring geometry by construction, so adjacency advantage partly reflects that choice. Repair assumes the partner knows your anchor label — the wrong-anchor sham is the authority check. No external replication. Next falsifiable: noisy/stale anchor labels, Wiener under common-mode drift, anneal schedule shape, ω=0.15 resonance mechanism, external replication on withheld seeds.

## Licence

SPDX-License-Identifier: AGPL-3.0-only
Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
