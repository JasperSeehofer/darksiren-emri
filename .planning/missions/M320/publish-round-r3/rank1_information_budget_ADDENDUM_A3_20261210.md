# Rank-1 information budget — derivation addendum A3 (C-10 presentation, round 3)

*Mission M320 scope item D3, 2026-12-10. Status: **presented / PENDING-AUTHOR** (new row in
`docs/gates/PHYSICS-GATE-LEDGER.md`). Amends `docs/derivations/rank1_information_budget.md` and
`docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` (both landed, unchanged).
Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md`. The owner's
answer on card `m316-r2` Q1 ("Approve the amended derivation", booked in
`docs/RANK1_APPROVAL_20261210.md`) approves round 2 only; it does not approve this addendum, which
goes to Q1 of this round's end card (`m320-r3`) as a [RULE]. Every number computed under it is
provisional until then. The code is a new file under `analysis/rank1/` (`joint_likelihood.py`); no
physics-trigger file changes and nothing under `darksiren_emri/` changes (R24, C-26).*

**The likelihood itself is the approved one, unchanged**: ln L(θ) = Σ_i ln numerator_i(θ) − N ln α(θ)
(`analysis/rank1/budget.py:424–472` for the numerator; `analysis/rank1/expected_fisher.py:82–103`
for α on A1's 3,000-node grid), z_max 3.0, κ₀ and the horizon as round 2 fitted them, the comb
divided by its exact expectation, GLADE+ today. Three things are new: (1) the estimator (a
posterior and its Laplace approximation instead of a Fisher matrix), (2) the per-event z-grid,
centred on the data rather than on the true redshift, (3) the frozen-table realisation used as the
data. For each, the five C-10 items: old formula with file:line, new formula, reference, units,
limiting cases; regression tests in § 4.

## 1. The estimator: Fisher matrix → posterior (R_post) and its Laplace form (R_Lap)

**Old** (A1 § 1; `expected_fisher.py:224–277`): R = σ_h,marg/σ_h,cond from F_exp, the expected
Fisher averaged over model-drawn sets, evaluated at the fiducial θ₀:
σ_h,cond = F_hh^(−1/2), σ_h,marg = [(F + P)⁻¹]_hh^(1/2).

**New:**

- p(θ | d) ∝ L(d | θ) π(θ), θ = (h, κ, s, a, σ_rel); π: h flat on [0.23, 1.23]; κ, s, a, σ_rel
  Gaussian about the fiducials with widths 0.5, 0.3, 0.5 dex, 0.2 dex (round 1 § 3), truncated at
  ± 5 prior σ, σ_rel ≥ 0.05 dex.
- **R_post** = sd(h | d) with the four nuisances marginalised (MCMC, emcee's affine-invariant
  ensemble sampler) ÷ sd(h | d, nuisances fixed at the fiducials) (a 401-node grid in h).
- **R_Lap** = √[(H + P)⁻¹]_hh · √H_hh with H = −∂∂ ln L at the joint maximum θ̂ of the
  posterior (central differences, A1's steps), P the prior precision of round 1 § 3.

**Reference.** Laplace's method and the Bernstein–von Mises theorem (e.g. van der Vaart 1998,
*Asymptotic Statistics*, ch. 10): for a regular model, p(θ | d) → N(θ̂, (H + P)⁻¹) and
E_θ[H] = I(θ). Goodman & Weare (2010), CAMCOS 5, 65; Foreman-Mackey et al. (2013), PASP 125, 306
(emcee); Sokal (1997) for the integrated autocorrelation time.

**Units.** h dimensionless (H₀ = 100 h km s⁻¹ Mpc⁻¹); every σ and R as in A1; R dimensionless.

**Limiting cases.** (a) Gaussian likelihood, Gaussian priors: R_post = R_Lap = the Fisher R
with F → H (test). (b) Nuisances with vanishing prior width: R_post → 1 and R_Lap → 1. (c) On
average over model-drawn sets, H → F_exp (information equality), so the band median of R_Lap
→ R_H/R_OPG of round 2 when the model is regular. (d) A flat direction (H + P not positive
definite) gives R_Lap = +∞; the posterior stays proper through the bounded h prior, so R_post is
finite but its 99 % interval touches the support (the registered UNDEFINED).

**Why one table and a model band.** R_post is one table's number; its spread over tables drawn
from the model is what the round-2 model predicts for "one table". The model band (2.5–97.5 %
of R_Lap over 64 model-drawn sets) is that spread; F_exp's R is its centre only for a regular,
Gaussian likelihood.

## 2. The per-event z-grid: centred on the true z → centred on the data at the h evaluated

**Old** (`budget.py:319–328`; `expected_fisher.py:212–220`): nodes ẑ_i ± (10 σ_z + 0.01 ẑ_i),
161 nodes, centred on the event's **true** z, σ_z = (σ_dL/d_L)(1 + z)/γ(z), γ = d ln d_L / d ln(1+z).
Built for derivatives at h = 0.73: the GW factor exp[−½((d̂ − d_L(z, h))/σ_dL)²] peaks at
z(d̂, h), which leaves the grid once |Δh|/h ≳ 10 σ_z/z.

**New:** z_c,i(h) = z(d̂_i, h); σ_z = (σ_dL/d̂)(1 + z_c)/γ(z_c); nodes z_c ± (10 σ_z + 0.01 z_c),
161 nodes, clipped to [1e-3, z_max], recomputed at every h evaluated. The catalogue contrast on
these nodes: C(z) = [Σ_j m_j N(z; z_j, σ_j) + host term] / Σ_j λ̂_j N(z; z_j, σ_j), with round 1's
counts m_j and smoothed mean λ̂_j on round 1's window zb (fixed by the data), and C = 1 outside
the window (no catalogue information: the field's expectation). Numerically, the two sums are
evaluated exactly at zb's 401 nodes and midpoints and interpolated linearly between them (error
∝ (Δz/σ_photo)²/8 ≈ 10⁻⁵, checked against the exact sums).

**Reference.** Standard quadrature: the integrand ∝ exp[−½((d̂ − d_L)/σ_dL)²] has its mass within
± 10 σ_z of z(d̂, h) (Gaussian tail < 10⁻²²); the 1 % margin covers the h-dependence of the other
factors. **Units:** z dimensionless; σ_dL and d̂ in Gpc. **Limiting cases:** (a) at h = 0.73 and
σ_dL → 0, z_c → the true z and the new grid → the old one; (b) doubled nodes and doubled width
change ln L by ≤ 0.1 nat (registered grid check); (c) C ≡ 1 recovers the population-only
information channel.

## 3. The data: one frozen table through round 1's realisation recipe

**Old:** round 1 averaged the observed information over R = 8 realisations (seeds 192000–192007)
of d̂ and the comb (`budget.py:584–605`); round 2 drew model sets (A1 § 2).

**New:** one realisation, noise seed 192000 (round 1's first): d̂ = d_L + σ_dL ε and the GLADE+
comb from `default_rng(192000)`, the field drawn on round 1's grid (`budget.event_zgrid`) by a
function that repeats `budget.build_comb`'s random calls and is bit-checked against it. The other
seven seeds give the noise-seed row (how much one draw moves R_Lap).

**Reference:** round 1 § 1. **Units:** as round 1. **Limiting case:** the field's C on round 1's
grid equals `build_comb`'s bit for bit (checked before any posterior).

## 4. Regression tests (`darksiren_emri_test/rank1/test_joint_likelihood.py`, new)

- Gaussian toy: R_Lap equals the closed-form marginal/conditional ratio.
- Field: the replicated draw equals `build_comb`'s C bit for bit on a small synthetic set; the
  interpolated C agrees with the exact sums; C = 1 outside the window.
- Data-centred grid: at h = 0.73 with tiny σ_dL it reproduces the true-z grid's centre; nodes stay
  in [1e-3, z_max].
- Bounds and prior: −∞ outside the support; the Gaussian prior's value.
- Batch-means and reweighting helpers on synthetic chains (identity weights at σ_κ = 0.5).

## 5. Disclosed simplifications

- The likelihood treats σ_dL as given, whereas the frozen table's σ_dL and SNR come from the same
  detector scaling (the "σ_dL link", item 1 of this round); unchanged here.
- C = 1 outside round 1's window: where a chain sample moves an event's grid outside the window,
  the catalogue term carries no information there. The readout reports the share of samples where
  this happens with f_cat > 0.01.
- The model band uses Laplace R_Lap per set, not a chain per set (cost); R_post and R_Lap on the
  table are compared like for like, and a "non-Gaussian" flag marks |R_post/R_Lap − 1| > 0.10.
