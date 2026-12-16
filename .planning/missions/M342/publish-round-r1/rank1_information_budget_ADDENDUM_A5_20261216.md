# Rank-1 information budget — derivation addendum A5 (C-10 presentation, M342)

*Mission M342 scope item D5, 2026-12-16. Status: **presented / PENDING-AUTHOR** (new row in
`docs/gates/PHYSICS-GATE-LEDGER.md`); approval is Q1 of end card `m342-r1` [RULE]. Extends D3
(`rank1_information_budget_ADDENDUM_A3_20261210.md`, approved, unchanged). Registration:
`.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md` (md5 `e27fe6e19fa898806fbc3ca052d141a7`).
The likelihood is the approved one: ln L(θ) = Σ_i ln numerator_i − N ln α. New files under
`analysis/rank1/` only; nothing under `darksiren_emri/` changes (R24, C-26).*

## 1. Golden hosts on the GLADE+ base, inside the joint fit

**Old** (`budget.py:298–306`, `:331–420`; `joint_likelihood.py:171–255`): pointed spectroscopy exists
only with N = 20 on the LSST base, and the joint fit's field draw covers GLADE+ today without golden
hosts.
**New:** a boolean mask g, the N events with the smallest
k_exp = n_cat(M*_lim,LSST(z)) · A_eff · dV/dz dΩ · 4 σ_z,GW at the true z and h = 0.73 (round 1's rule).
The mask is passed to any base. For a golden event, as in `build_comb`,

C_i(z) = N(z; z_h, σ_s) / n̄_i(z), σ_s = 0.001(1 + z_i), z_h = z_i + σ_s ε, f_cat = 1,
n̄_i(z) = n_cat(M*_lim,base(z)) · A_eff,i · dV/dz dΩ(z, 0.73).

Every other event keeps the base's own comb. The draw repeats `build_comb`'s random calls in number
and order. C is evaluated by the exact sums at any z; a golden host's kernel is not cut at a window.
**Reference:** round 1 § 4 and its derivation; Schutz (1986), Nature 323, 310 (distance plus host
redshift gives H₀).
**Units:** the kernel and n̄ are both per unit z, so C is dimensionless.
**Limits:** (a) N = 0 on GLADE+ is D3's field, bit for bit; (b) N = 20 on the LSST base is
`build_comb`'s C, bit for bit; (c) for σ_s → 0 the numerator tends to a function of h through
d_L(z_h, h), so one event gives σ_h/h → σ_dL/d_L, and for σ_dL → 0 it gives
σ_h/h → γ σ_s/(1 + z), with γ = d ln d_L/d ln(1 + z). Neither involves κ, s, a or σ_rel, so R → 1.
**Disclosed:** the host is identified with certainty. n̄ fixes a θ-independent weight; its slope
across the narrow kernel moves a host's effective z by about σ_s² d ln n̄/dz, far below σ_s.

## 2. The profile pull P_LR

**Old:** P = (h_MAP − 0.73)/s.d._Laplace (D3 § 1), which trusts the curvature at the maximum.
**New:** P_LR = sign(h_MAP − 0.73) √(2 Δ), with
Δ = ln post(θ̂) − max over (κ, s, a, σ_rel) of ln post(0.73, κ, s, a, σ_rel), and `lnpost` the landed one.
**Reference:** Wilks (1938), Ann. Math. Stat. 9, 60; Cox & Hinkley (1974), *Theoretical Statistics*, ch. 9.
**Units:** dimensionless, a number of standard deviations.
**Limits:** (a) Gaussian posterior: the profile over the nuisances equals the marginal, so
P_LR = P exactly; (b) h_MAP = 0.73 gives 0; (c) nuisances fixed: the usual likelihood-ratio pull.

## 3. Regression tests (`darksiren_emri_test/rank1/test_golden.py`, new; none runs a MAP)

Both bit checks on a small set; the golden C against the closed form k/n̄ off the drawing grid; the
mask's size, nesting in N and independence of the base; P_LR = P on a Gaussian ln posterior; limit (c)
of § 1 on one golden event.
