# Rank-1 information budget — derivation addendum A4 (C-10 presentation, M329)

*Mission M329 scope item 2 (D4), 2026-12-13. Status: **presented / PENDING-AUTHOR** (new row in
`docs/gates/PHYSICS-GATE-LEDGER.md`). Amends addendum D3,
`docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md` (landed, unchanged; itself
presented / PENDING-AUTHOR on end card `m320-r3` Q1). Registration: amendment A4,
`.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md` (md5
`1d84224a5a52ad8393bfedacce247e5d`), width variant **A** (§4-A). Approval goes to Q1 of this
mission's end card (`m329-r1`) as a [RULE]; every number computed under it is provisional. The code
is new files under `analysis/rank1/`; no physics-trigger file and nothing under `darksiren_emri/`
changes (R24, C-26). The likelihood is the approved one, unchanged; only the point at which the
widening factor's denominator holds the population fixed moves.*

## 1. Definition

**Old** (D3 § 1; `analysis/rank1/joint_likelihood.py:430–450`, `cond_sd`):
R_post = sd(h | d) ÷ sd(h | d, κ, s, a, σ_rel = **fiducials**), the denominator on a 401-node grid in
h over [0.23, 1.23], trapezoid-normalised, then a second 401-node grid over mean ± 8 s.d. (clipped
to the support), whose s.d. is used.

**New** (A4 §4-A): **F_A4** = sd(h | d) ÷ **σ_A4**, with
σ_A4 = sd(h | d, (κ, s, a, σ_rel) = **θ̂'s values**), θ̂ the MAP of the full posterior on the table
from this run's own MAP step (`pre_chain.json`, `map.theta`). Same grids, same normalisation, same
refinement, same edge-mass report (within 0.02 of either edge, on the first grid). With the
nuisances fixed their prior is a constant, so σ_A4 is the s.d. of the normalised likelihood in h
at θ̂'s nuisances, flat in h on [0.23, 1.23]. The numerator and its Monte Carlo error are unchanged
(pooled post-burn-in chain; 20 batch means, `joint_likelihood.py:453`, with σ_A4 as `sd`).
Printed beside, never deciding: the registered R_post (fiducial denominator) and the curvature
width at θ̂, 1/√H_hh (`laplace.sd_cond`, variant B's denominator), as the owner's reading of
2026-12-13 says: the grid width is the registered one, the curvature width a labelled second
number never chosen after a look at the results.

## 2. Units and limits

h is dimensionless (H₀ / 100 km s⁻¹ Mpc⁻¹); σ_A4 and sd(h | d) are both in h, so F_A4 is
dimensionless. σ_A4 ∈ (0, 0.289], the upper value that of a flat density on the unit-width support.
F_A4 ≥ 0; it is not bounded below by 1 (the two widths are conditional on different points: an
s.d. conditional on θ̂'s nuisances can exceed one marginalised over them where the likelihood is
not Gaussian).

## 3. Limiting cases

(a) **Fixed point = fiducials** gives the registered denominator: σ_A4(θ_fix = fiducials) =
`cond_sd`'s value, bit for bit, because the grids, the order of evaluation and the arithmetic are
the same. On round 3's table: 0.03838280800741192 (`results/rank1_r3_20261210/joint/
headline_seed61000/headline.json`, `cond.sd`) — A4 §4-A's own check, run before any F_A4 is read.
(b) **Gaussian likelihood in θ, support wide against the width:** the conditional s.d. of h at any
fixed nuisance point is 1/√H_hh, independent of that point, so σ_A4 = the fiducial grid width =
1/√H_hh and F_A4 = R_post = sd(h | d) · √H_hh, which equals R_Lap under a Gaussian posterior.
(c) **Nuisances with vanishing prior width about the fiducials:** θ̂'s nuisances → the fiducials,
so case (a) applies and F_A4 → R_post → 1.

## 4. Reference

D3 § 1 (estimator, Laplace form; van der Vaart 1998, *Asymptotic Statistics*, ch. 10; Goodman &
Weare 2010; Foreman-Mackey et al. 2013); A3 §6 "Conditional s.d." (the grid recipe); A4 §4-A (the
move of the fixed point, the owner's ruling Q2 of card `darksiren-cluster-run-2026-12-11`, variant
A on card `darksiren-a4-cluster-chain-2026-12-11`).

## 5. Regression tests

`darksiren_emri_test/rank1/test_a4_best_fit_width.py` (new): (i) with the fixed point at the
fiducials, the new function equals the landed `cond_sd` bit for bit on a small synthetic case
(limiting case (a)); (ii) on a Gaussian likelihood in h with the nuisances entering only through a
shift, the grid width equals the analytic σ at two different fixed points (limiting case (b));
(iii) the edge-mass and refinement fields have the landed meaning. The full-table check of § 3 (a)
runs on the brain host in round 2 (`results/rank1_a4_20261213/factor/`).
