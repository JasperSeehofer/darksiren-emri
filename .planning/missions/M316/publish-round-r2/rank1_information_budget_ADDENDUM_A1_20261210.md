# Rank-1 information budget — derivation addendum A1 (C-10 presentation, round 2)

*Mission M316 scope item D, 2026-12-10. Status: **presented / PENDING-AUTHOR** (new row in
`docs/gates/PHYSICS-GATE-LEDGER.md`). Amends `docs/derivations/rank1_information_budget.md`
(landed, unchanged). Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md`.
Corrections to the round-1 text: `docs/RANK1_ERRATUM_20261210.md`. The owner's answer of 2026-12-09
("Approve with changes") authorises this re-derivation and re-run; it does not approve it. Every
number computed from it is provisional until the owner approves this addendum (end card `m316-r2`,
Q1, [RULE]). The code is new files under `analysis/rank1/`; no physics-trigger file changes and
nothing under `darksiren_emri/` changes (R24, C-26).*

Four things change: (1) the estimator, (2) the model-draw and distance-error recipe, (3) the
integration range with the re-fit of κ₀ and the horizon, (4) the comb normaliser's text. § 1.5 is
restated in its corrected general form (5). For each, the five C-10 items: old formula with
file:line, new formula, reference, units, limiting cases; regression tests are listed in § 6.

## 1. The estimator: observed information on the table → expected Fisher on model draws

**Old** (`docs/derivations/rank1_information_budget.md:76–78`; `analysis/rank1/budget.py:477–550`,
`hessian_terms` + `fisher`): F = mean over R = 8 noise/catalogue realisations of the *frozen table*
of the negative finite-difference Hessian of ln L at the truth,
F_obs = Σ_i H_i − N H_α, H_i = −∂∂ ln numerator_i, H_α = −∂∂ ln α.

**New:**

  F_exp = (1/K) Σ_{k=1..K} Σ_{i ∈ set k} s_ik s_ikᵀ,  s_ik = ∇θ ln numerator_ik − ∇θ ln α,

where each set k is N_T events drawn from the calibrated model (§ 2), and ∇ is the round-1 central
difference (steps h 0.002, κ 0.02, s 0.02, a 0.02, σ_rel 0.02, Ω_m 0.005) at θ₀ = the round-1
fiducials. This is `budget.py:fisher_opg` (`:539–544`) averaged over sets. σ_h,cond = F_exp,hh^(−1/2),
σ_h,marg = [(F_exp + P)⁻¹]_hh^(1/2), R = σ_h,marg/σ_h,cond.

**Why it is the right object.** The Fisher information is I(θ) = E_θ[s sᵀ] = −E_θ[∂∂ ln L] (the
information equality), with the expectation over data drawn *from the model at θ₀*. Round 1 took
−∂∂ ln L on one real table; when the model does not reproduce that table (or one realisation sits
far in a tail) the observed curvature need not be positive definite, which is what happened (F + P
had a negative (h, κ) eigenvalue). F_exp is positive semi-definite by construction and is the
Cramér–Rao object a forecast uses. Its Monte Carlo error is estimated by a bootstrap over the K sets.
The negative-Hessian mean F_H = (1/K) Σ_k (Σ_i H_ik − N_T H_α) is computed on the same sets as a
regularity check: if the model and the numerics are right, F_H ≈ F_exp (A1 item 3).

**Reference.** Fisher information and the information equality: Cramér (1946); for gravitational-wave
forecasting Vallisneri 2008 (arXiv:gr-qc/0703086) §II; for selection-corrected population
likelihoods Mandel, Farr & Gair 2019 (arXiv:1809.02063), whose per-event score s_i = ∇ ln
numerator_i − ∇ ln α has zero mean under detected-population draws.

**Units.** s has units of θ⁻¹ (h dimensionless ⇒ F_hh in h⁻²); the outer product is in θ_j⁻¹ θ_k⁻¹,
like the Hessian; P in the same units (1/σ²).

**Limiting cases.**
- (L-a) **Gaussian toy**: d̂ ~ N(μ(θ), σ) drawn from the model, score (d̂ − μ)μ′/σ² ⇒ E[s²] = μ′²/σ²,
  the Hessian expectation. Tested: the OPG mean over draws matches the analytic Fisher to Monte
  Carlo accuracy.
- (L-b) **Zero mean score**: under model draws E[s] = 0 for every parameter, up to the σ_dL link of
  § 2 (A1 item 3).
- (L-c) **Zero prior width** ⇒ σ_marg → σ_cond (round-1 limiting case 4, unchanged).

## 2. The model-draw and distance-error recipe

**Old** (`budget.py:584–605`, `realisation`): the frozen table's events with their own σ_dL and sky
area; only d̂ = d_L + σ_dL ε, the impostors and the host cataloguing were redrawn. (The read's
numeric re-derivation drew model events but resampled σ_dL/d_L from the whole table regardless of
distance, which gave far-away model events the small errors of nearby ones.)

**New** (A1 item 4, fixed by the mission page). Each event: (z, log₁₀M) from p_pop(z|κ₀)φ(M|s₀) on
[1e-3, z_max] × [1e4, 1e7] M☉; M_z = M(1+z); ln d_hor ~ N(μ_hor(ln M_z), σ_hor); kept iff
d_L(z, 0.73) < d_hor; SNR = 20 d_hor/d_L; σ_dL = d_L · c/SNR with c drawn from the table's
c_i = SNR_i σ_dL,i/d_L,i; d̂ = d_L + σ_dL ε; M̂_z exact; Σ_sky of a random table row scaled by
(SNR_row/SNR)², i.e. A_eff = A_eff,row (SNR_row/SNR)² (A_eff ∝ √det Σ_sky, and det of a 2×2 matrix
scaled by k is k² det). Impostors, comb and host cataloguing as in round 1 §1 (`budget.py:331–410`).

**Consistency with P_det.** Pr(kept | z, M_z) = Pr(ln d_hor > ln d_L) = Φ([μ_hor(ln M_z) − ln
d_L]/σ_hor) = P_det(d_L, M_z), the model's own selection: the kept events are draws from the
detected population p_pop φ P_det/α, so the likelihood is correctly specified for the (z, M_z)
part. The distance error follows the Fisher scaling σ_dL/d_L = c/SNR (SNR ∝ 1/d_L at fixed
intrinsic parameters; c carries the table's spread of degeneracies). The likelihood treats σ_dL as
given, whereas the draw ties it to d_L; this is a second-order link (A1 item 3), the reason the
zero-mean-score check is a flag and not a criterion.

**Reference.** SNR ∝ 1/d_L and the horizon d_hor = d_L SNR/SNR_thr: round 1 §1.1, threshold C-3
(SNR 20). Fisher σ_dL/d_L ∝ 1/SNR: Cutler & Flanagan 1994 (gr-qc/9402014) — amplitude-only
dependence on d_L.

**Units.** d_L, d_hor, σ_dL in Gpc; c, SNR dimensionless; A_eff in sr.

**Limiting cases.**
- (L-d) **Selection consistency**: the empirical kept fraction at fixed (z, M_z) equals P_det;
  tested on a grid cell.
- (L-e) **Error scaling**: σ_dL/d_L × SNR is drawn from the table's distribution of c (tested: the
  draw's c set is a subset of the table's).

## 3. The integration range and the re-fit of κ₀ and the horizon

**Old** (`budget.py:685`): z_max = 1.3 × the table's largest true z (1.44 for seed61000, 1.32 for
seed62000); α on 600 linear nodes (`budget.py:242`, `NZ_POP`). At that edge P_det is still
0.6–2.9 % (the read, difference 6): the model's population is cut where events are still detected,
and a model-drawn set then piles up information on h at the edge.

**New** (A1 items 5, 7): z_max = 3.0 (4.0 if P_det(d_L(3.0, 0.73), heaviest table M_z) > 1e-4). α
and every population integral on a global grid of 3,000 nodes uniform in ln(1+z) on [1e-3, z_max]
(the round-1 mass grid of 121 nodes on [4, 7] dex is kept for α). κ₀ and the horizon (μ_hor, σ_hor)
re-fitted at the new z_max by round 1's procedure (§2.1: maximum likelihood of the detected (z_i,
M̂_z,i) on the κ grid −3…5 step 0.05, alternated twice with the weighted P_det fit
`budget.py:fit_selection`), with α evaluated on the new grid. Per-event numerators on round 1's
161-node grids (±10 σ_z + 1 % of z), clipped to [1e-3, z_max].

  α(θ) = ∫_{1e-3}^{z_max} dz p_pop(z|κ) ∫ dlog₁₀M φ(M|s) P_det(d_L(z,h), M(1+z)),

with dz = (1+z) d ln(1+z) on the ln(1+z)-uniform grid (trapezoid in z on the mapped nodes).

**Reference.** The read, difference 6 (R 1.27 with the edge vs 3.26/3.24 without).

**Units.** unchanged (α dimensionless up to a constant, round-1 § 3).

**Limiting cases.**
- (L-f) **No edge**: P_det(d_L(z_max), M_z,max) ≤ 1e-4, so extending z_max further changes ln α and
  its derivatives by ≤ 1e-4 relative (tested: α at z_max 3 vs 4 at the fitted horizon).
- (L-g) **Grid**: the 3,000-node ln(1+z) grid reproduces α on a 6,000-node grid to < 1e-4 relative
  (registered convergence row, A1 item 7, on R itself).

## 4. The comb normaliser (text only)

**Old text** (`rank1_information_budget.md:61–63`): C_i(z) = Σ_g K(z; ẑ_g)/n̄_cat,i(z).

**New text = the code** (`budget.py:388–400`): C_i(z) = comb_i(z)/E[comb_i(z)],
comb_i(z) = Σ_b m_b G(z; ẑ_b, σ_z(ẑ_b)) (+ the host kernel if catalogued), E[comb_i(z)] = Σ_b
λ̂_b G(z; ẑ_b, σ_z(ẑ_b)), m_b ~ Poisson(λ̂_b), λ̂ = the photo-z-smoothed catalogued count in A_eff,i.
Then E[C_i(z)] = 1 exactly over impostor realisations (no host), so a field of impostors carries no
information and the population-only limit (C ≡ 1) is the mean of the catalogue model.

**Reference.** Gray et al. 2020 (arXiv:1908.06050) — the in-catalogue term normalised by the
expected catalogued number; the read, difference 3. **Units** dimensionless. **Limiting case** (L-h):
mean of C over impostor draws = 1 (tested, the round-1 test of the population-only limit plus a new
mean-comb test). No number changes (the code always used this form; erratum E-2).

## 5. § 1.5 in its corrected general form

On both branches of φ, ln φ(M̂_z/(1+z)|s) = s(log₁₀M̂_z − log₁₀(1+z) − 5) ln10 + b·(…) − ln Z(s),
where the below-1e5 branch adds 0.5(log₁₀M − 5) ln10, which carries no s. With p_pop ∝
(1+z)^(κ₀+κ−1):

  (∂_s + ∂_κ) ln[p_pop φ] = ln10 (log₁₀M̂_z,i − 5) − ln(1+z) + ln(1+z) − ∂_s ln Z = ln(M̂_z,i/10⁵) − ∂_s ln Z,

independent of z and of h. The catalogue factor f_cat C + 1 − f_cat and the GW kernel and P_det carry
no s or κ. So (∂_s + ∂_κ) ln numerator_i = ln(M̂_z,i/10⁵) − ∂_s ln Z is a data constant and
∂_h(∂_s + ∂_κ) ln numerator_i = 0 for every event, which gives, for the Fisher Σ_i H_i − N H_α and
for its expectation,

  **F_hs + F_hκ = N ∂_h(∂_s + ∂_κ) ln α**,

kink, mass edges, catalogue term and M_z-dependent selection included (the edges: φ vanishes outside
[1e4, 1e7] identically in s and κ, so ln numerator keeps the property wherever it is finite). For
the expected Fisher (OPG form) the same algebra gives the score form: since ∂_j ln α is the
detected-population mean of ∂_j ln[p_pop φ], the (s + κ) score of event i is
s_s,i + s_κ,i = ln M̂_z,i − E_det[ln M_z], a centred function of the measured detector-frame mass
alone, with no z and no h; so F_exp,hs + F_exp,hκ = E[Σ_i s_h,i (ln M̂_z,i − E_det[ln M_z])], and in
the h-direction the mass slope acts as a rate-evolution prior (advisor Q3). For mass-independent selection ∂_s ln α = 0
(φ normalised), and the identity reduces to round 1's F_hs = −F_hκ + N ∂_h∂_κ ln α.

**Regression test** (new): on a small model-drawn set with the kink and the quadratic M_z-dependent
horizon, the finite-difference F_hs + F_hκ of Σ_i H_i − N H_α equals N ∂_h(∂_s + ∂_κ) ln α to the
finite-difference tolerance, and the per-event (∂_s + ∂_κ) ln numerator_i equals ln(M̂_z,i/10⁵) − ∂_s
ln Z to 1e-6.

## 6. Regression tests (`darksiren_emri_test/rank1/test_expected_fisher.py`, new)

1. (L-a) Gaussian toy: OPG over model draws = analytic Fisher within 3 Monte Carlo s.e.
2. (L-b) mean score ≈ 0 for a small model-drawn set in the population-only information channel
   (loose tolerance; the strict check is the run's registered flag).
3. (L-c) zero prior width → σ_marg = σ_cond (reuses `budget.sigmas`).
4. (L-d) selection consistency of the draw: kept fraction at a fixed (z, M_z) cell ≈ P_det.
5. (L-e) error scaling: σ_dL·SNR/d_L of every drawn event is one of the table's c_i.
6. (L-f) α converged at z_max: ln α at z_max 3 vs 4 differs < 1e-4 at the fitted horizon (fast
   synthetic selection).
7. (L-g) the ln(1+z) grid: 3,000 vs 6,000 nodes, |Δ ln α| < 1e-4.
8. (L-h) mean comb contrast over impostor draws = 1.
9. § 5: the identity with the kink and M_z-dependent selection (two forms above).
10. Determinism: same seed ⇒ same F_exp; input md5 pins (reused from round 1).

## 7. Disclosed simplifications (added to round 1 § 6)

The OPG estimator inherits round 1's central-difference steps; it is a Monte Carlo average with
K = 16 (or 8) sets, whose error is quoted (bootstrap over sets) and is not data noise. The model
draws use the fitted horizon and κ₀, so F_exp is the information *the model* expects, not the
information *in the table*; the gap between the two is what round 1's observed-information verdict
measured, and the diagnostic row (A1 item 12) keeps it in view. c (the SNR-normalised distance
error) is drawn independently of (z, M_z) — the table's correlation of c with mass and sky is not
kept. Mass weighting of candidates stays off; no clustering; SMF without z-evolution (round 1).
