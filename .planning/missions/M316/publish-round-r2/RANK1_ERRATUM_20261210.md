# Rank-1 information budget — erratum (2026-12-10)

*Mission M316 (Rank 1, round 2), scope item E. Dated erratum to the round-1 Rank-1 record of
mission M192 (landed `dfe5661a`, 2026-11-13). **No landed file is edited**: each entry names the
file:line it corrects; the corrected text lives here and in the derivation addendum
`docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md`. Authority: the owner's answer
of 2026-12-09 on card `m192-rank1-read-2026-12-09`, Q1 "Approve with changes", change (d) ("§ 1.5
corrected, and the N = 139 and bin-misfit claims dropped"). Evidence: the independent read of
2026-12-09 (garden `wiki/analyses/darksiren-rank1-independent-read-2026-12-09.md`, verdict
CONFIRMED-WITH-CAVEATS; differences 1, 2, 3 and 5). Every Rank-1 number stays provisional until
the owner approves the amended derivation (C-10).*

## E-1 — § 1.5, the slope–evolution identity

**Corrects:** `docs/derivations/rank1_information_budget.md:91` ("The kink at 1e5 and the
M_z-dependent selection break the identity") and its limiting case 5 at `:125–126` ("without the
kink and with mass-independent selection, F_hs = −F_hκ + N ∂_h∂_κ ln α").

**Wrong:** the kink and the M_z-dependent selection do not break the identity. Also wrong at
`:87–88`: ∂_s ln α is not −∂_s ln Z(s).

**Right:** on both branches of φ, (∂_s + ∂_κ) ln ρ_i = ln(M̂_z,i/10⁵) + const: the (1+z) dependence
of the s-score (through M = M̂_z/(1+z)) cancels the κ-score's ln(1+z) exactly, and the +0.5 below
10⁵ carries no s. The sum carries no z and no h, so event by event ∂_h(∂_s + ∂_κ) ln numerator_i =
0, with the kink, the mass edges, the catalogue term and the M_z-dependent selection included. The
exact form is

  **F_hs + F_hκ = N ∂_h(∂_s + ∂_κ) ln α**

for the Fisher built as Σ_i(−∂∂ ln numerator_i) + N ∂∂ ln α. In general ∂_s ln α is the
detected-population mean of ∂_s ln φ (φ normalised). For the pure power law with mass-independent
selection, ∫ φ dlog₁₀M = 1 at every z, so α does not depend on s: **∂_s ln α = 0**, not −∂_s ln Z(s)
as `:87–88` state. The identity reduces to round 1's N ∂_h∂_κ ln α exactly when ∂_h∂_s ln α = 0
(mass-independent selection).

**Evidence:** the read's referee, § 1.5 row (analytic check −51.72 against −51.73; numeric check to
0.01). **No number changes**: the identity was used only as a test anchor. A new regression test of
the identity with the kink is added in round 2 (`darksiren_emri_test/rank1/test_expected_fisher.py`).

## E-2 — the comb normaliser

**Corrects:** `docs/derivations/rank1_information_budget.md:61–63` ("C_i(z) … Σ_g K(z; ẑ_g) /
n̄_cat,i(z), with … n̄_cat,i(z) = n_cat(z) A_eff,i (dV_c/dz dΩ) the expected catalogued density") and
`.planning/missions/M192/PREREGISTRATION_RANK1.md:59–60` ("/ (its expectation n̄_cat,i(z))").

**Wrong:** the text divides the comb by the expected catalogued density n̄_cat,i(z). Then ⟨C_i⟩ ≠ 1
where n̄ varies on the photo-z kernel scale (E[C] − 1 ≈ 2σ_z²/z², +22 % at z = 0.1).

**Right, and what the code does:** C_i(z) = comb_i(z) / E[comb_i(z)], the comb divided by its exact
expectation, E[comb_i(z)] = Σ_b G(z; ẑ_b) λ̂_b with λ̂ the photo-z-smoothed Poisson mean of the
catalogued count (`analysis/rank1/budget.py:388–400`, `expc = G @ lam_hat`). With this normaliser
⟨C_i⟩ = 1 exactly over impostor realisations. **No number changes**: every round-1 number was
computed with the code's form.

**Evidence:** the read, difference 3 (one re-derivation that followed the text literally broke the
LSST row, σ_h 0.282; with the code's form 0.0478).

## E-3 — the N = 139 claim is withdrawn

**Withdraws, as evidence:** "positive definite, R = 6.4" (and R_LSST 3.9, R_spec 1.004, σ_h,cond
0.165 / 0.014) at
- `docs/RANK1_NOTE.md:29–30` and `:53`;
- `results/rank1_20261110/BUDGET_READOUT.md:80–82` (the `pozzoli_N139` rows) and `:142` (last
  sentence);
- `.planning/missions/M192/REPORT-R1.md:72` ("At N = 139, R = 6.4").

**Reason:** the row is a median over ten random subsets taken with `np.nanmedian`
(`analysis/rank1/budget.py:764`), i.e. over the positive-definite subsets only; how many there were
is not recorded. At N = 139 the matrix sits on the positive-definite boundary: the read's scaled
check F × 139/1590 + P gives eigenvalues −0.61, 30.7, 55.1 with the filed matrix (not positive
definite) and +0.13, 31.9, 56.7 with the re-derived one (R ≈ 7.2); the 10 % gap in F_hh (400 vs
442) flips it. On the boundary R → ∞, so the row is not a usable diagnostic. Round 2 computes the
N = 139 row only by scaling, F_exp × 139/N + P (amendment A1 item 11). The round-1 verdict
(INCONCLUSIVE) does not change.

## E-4 — the bin-misfit inference is withdrawn

**Withdraws:** the inference that negative observed information in a redshift bin proves the model
misfits the table's z > 0.5 tail, at
- `docs/RANK1_NOTE.md:48–49` ("The model's redshift distribution and selection do not reproduce the
  table's z > 0.5 tail, and the per-bin observed information is negative there");
- `results/rank1_20261110/BUDGET_READOUT.md:144` (item (iii): "Observed information per bin is
  negative above z = 0.5, so those rows are blank: the model's p(z) and P_det do not reproduce the
  table's high-z tail (misspecification …)");
- `.planning/missions/M192/REPORT-R1.md:10–12` ("The model's p(z | κ) and fitted P_det do not
  reproduce the table's z > 0.5 tail … The observed curvature in (h, κ) is a saddle there").

**Reason:** negative information in a redshift bin also appears on data drawn from the model itself
(the read, difference 5: F_hh < 0 in the [0.5, 0.75) bin on the numeric re-derivation's model-drawn
sets). Round 1's bin rows carried the whole-sample α curvature per event; they are bookkeeping, not
Fisher matrices, so their sign proves nothing about misfit. Round 2 reports bin rows only as additive
per-bin expected information (A1 item 11).

**What stays**, quoting the read: "the table's Hessian keeps |corr| > 1 (−1.02, −1.05) without the
edge: misfit remains a second cause of the verdict." E-4 withdraws only the inference from negative
per-bin information, not misfit as a cause.

## Not changed by this erratum

The round-1 registered verdict (INCONCLUSIVE), the GLADE+ σ_h,cond (0.050 / 0.055), the population
share (≈ 1), the spectroscopy row (σ_h 0.0037, R ≈ 1.006) and the post-hoc OPG R (2.73 / 2.77) stand
as filed, provisional. The read's open items (F_hh 400 vs 442/445; κ₀ ≈ −1.35 against the mock's
≈ (1+z)^1.3; the shared GLADE+ reading) are carried by the round-2 note, not resolved here.
