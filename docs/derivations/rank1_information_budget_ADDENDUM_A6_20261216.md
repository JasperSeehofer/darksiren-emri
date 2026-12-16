# Rank-1 information budget — derivation addendum A6 (C-10 presentation, M344)

*Mission M344 item D6, 2026-12-16. Status: **presented / PENDING-AUTHOR** (new ledger row); approval is Q1 of end
card `m344-r1` [RULE]. Extends D3 (approved, unchanged). Registration:
`.planning/missions/M344/PREREGISTRATION_MISFIT_20261216.md` (md5 `8014d37f02bc98e2e2088800a49d9697`). New files under
`analysis/rank1/` only; nothing under `darksiren_emri/` changes (R24, C-26).*

**Old** (`budget.py:424–452`, `expected_fisher.py:82–103`), population-only information channel:
numerator_i = ∫ dz ρ(z, m_i(z)) N(d̂_i; d_L(z,h), σ_i) P_det(d_L(z,h), M_z,i), m_i = log₁₀[M_z,i/(1+z)],
α = ∫dz∫dm ρ(z, m) P_det(d_L(z,h), 10^m (1+z)), ln L = Σ ln numerator_i − N ln α, with
ρ = p_pop(z; κ₀+κ, h) · φ(m; s)/∫φ dm.

**New.** Only ρ changes, in the numerator and in α alike. Let q(m, z) = `Model1CrossCheck.emri_distribution(10^m, z)`,
set to 0 outside 4 < m < 7, 0 < z < 1.5 and where it is not positive.

| variant | ρ(z, m) | free |
|---|---|---|
| B1 whole law | q(m, z) | h |
| B2 mass law only | p_pop(z; κ₀+κ, h) · q_M(m), q_M = ∫q dz / ∬q | h, κ |
| B3 redshift law only | q_Z(z) · φ(m; s)/∫φ dm, q_Z = ∫q dm / ∬q | h, s |

**Tabulation.** q = R_emri(10^m) · g(m, z), g linear in m between 4, 4.5, 5, 5.5, 6, 6.5, 7 and log₁₀ R_emri linear
between the breaks log₁₀(1.2e5) and log₁₀(2.5e5). g is tabulated at those masses on a z grid of step 1e-4, R_emri on
both sides of its breaks, all by calls to the landed functions, and interpolated linearly.

**Reference.** Babak et al. (2017), arXiv:1703.09722 (model M1, the source of q); Mandel, Farr & Gair (2019),
arXiv:1809.02063 (the likelihood with α); Loredo (2004), arXiv:astro-ph/0409387.

**Units.** m is in dex and z is dimensionless, so q is a rate density per dex per unit z. `setup_emri_events_sampler`
samples (log₁₀ M, z) with no Jacobian, so q is already per dex. A constant factor in ρ cancels between Σ ln numerator
and N ln α. M_z = 10^m (1+z) at fixed M_z gives dm/d log₁₀M_z = 1, so no Jacobian enters.

**Limits.** (a) With ρ the landed p_pop · φ and no cut, the new code returns `joint_likelihood.lnlike` exactly.
(b) If q factorises as p_pop · φ, then B1, B2 and B3 coincide at that κ and s. (c) In B1 and B3 ρ carries no h: h enters
only through d_L(z, h); for σ → 0, ln numerator_i → ln ρ(z(d̂_i, h), m_i) + ln P_det − ln |∂d_L/∂z|. (d) ρ → c·ρ leaves
ln L unchanged.

**Self-check draws.** (z, m) from ρ at h = 0.73 and the nuisance's prior centre; detection, σ_dL and d̂ as
`expected_fisher.draw_events`. **P_LR**: D5 § 2. **KS distance**: sup |F_emp − F_model|; its reference is the 32 model
sets or the 32 independent draws, never the asymptotic law.
**Detection PIT**: p_i = [Φ(u_i) − Φ(v_i)]/[1 − Φ(v_i)], u_i = (ln d_hor,i − μ_hor(M_z,i))/σ_hor,
v_i = (ln d_L,i − μ_hor(M_z,i))/σ_hor, d_hor,i = d_L,i SNR_i/20; uniform if the fitted horizon is the true one,
whatever the population.
**Beside, refitted detection:** `fit_selection`'s weights with N_pop(< z) = ∫₀^z q_Z.

**Beside, not registered, deciding nothing.** The registration's § 2.2 found that the tables were drawn by
`dark_siren_injection.draw_mixture_hosts`, not from q. For its dark hosts (95 %), neglecting the (1 − f_k) factor,
ρ_T = p_pop(z; 0, h) φ(m; −0.43) for z < 1.5: the landed family at κ₀ + κ = 0 with a cut. Row T fits h under
ρ_T with the landed P_det, and again with P_det refitted under ρ_T. The formula is the landed one; the cut is new.

**Regression tests** (`darksiren_emri_test/rank1/test_misfit.py`, none runs a MAP): limits (a), (b) and (d); the table
against direct calls; the marginals' normalisation; the PIT uniform on model draws; a variant draw against its law;
KS against `scipy.stats.kstest`.
