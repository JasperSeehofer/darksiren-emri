# Rank 1, round 2 — expected Fisher readout (mission M316)

**Verdict: ABOVE — **non-regular** (provisional).** R_GLADE (GLADE+ today, FULL information channel, all events, σ_κ = 0.5) = **3.182 ± 0.025** on seed61000 and **3.229 ± 0.012** on seed62000 (± = bootstrap s.e. over the model-drawn sets: the Monte Carlo error of the expectation, not data noise). Rule: R - 2 s.e. >= 1.30 on seed61000 and the seed62000 row >= 1.30. Kill line 1.30 (the 2026-11-10 reviewer's judgment). Every number here is provisional until the owner approves the amended derivation (C-10).

Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md`. Derivation: `docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` (presented / PENDING-AUTHOR). σ_h in units of h (truth 0.73).

## κ-prior curve (A1 item 9; σ_κ = 0.5 is the headline, every other width is sensitivity)

| σ_κ | R seed61000 | s.e. | R seed62000 | s.e. |
|---|---|---|---|---|
| 0.125 | 1.313 | 0.003 | 1.316 | 0.003 |
| 0.25 | 1.904 | 0.006 | 1.925 | 0.007 |
| 0.5 | 3.182 | 0.025 | 3.229 | 0.012 |
| 1.0 | 5.078 | 0.118 | 5.149 | 0.015 |
| 2.0 | 6.675 | 0.280 | 6.753 | 0.021 |

Crossing width σ_κ* (R = 1.30, bisection with F_exp fixed): **0.122** (seed61000), 0.121 (seed62000).

## Registered checks (flags, never decisive)

- **Regularity** (seed61000, GLADE+ today, FULL, σ_κ = 0.5): F_H + P positive definite: True (smallest eigenvalue 4.18); R_H = 2.788 vs R_OPG = 3.182 (relative difference -0.124, tolerance 0.10). **NOT regular**.
- **Zero mean score** (headline cell, pooled over all K·N_T events, mean/s.e.): h +0.71, kappa -0.78, s +1.45, a -0.20, sig_rel -1.53. **pass** (tolerance 3 s.e.).
- **Convergence** (both node counts doubled on the same draws, seed61000, GLADE+ FULL): R 3.1824 → 3.1824 (-0.000 %); < 1 %: the standard grid stands.

## Scenarios — seed61000 (K = 16 sets of N_T = 1590)

| scenario | information channel | σ_h,cond | σ_h,marg | R | R s.e. | smallest eig(F_exp+P) |
|---|---|---|---|---|---|---|
| GLADE+ today | FULL | 0.0389 | 0.1239 | 3.182 | 0.025 | 4.02 |
| GLADE+ today | POPULATION only | 0.0390 | 0.1251 | 3.212 | 0.010 | 4.00 |
| GLADE+ today | ASSOCIATION increment | 1.5775 | 0.8990 | | | |
| LSST+Euclid photometry | FULL | 0.0388 | 0.1192 | 3.077 | 0.012 | 4.02 |
| LSST+Euclid photometry | POPULATION only | 0.0390 | 0.1251 | 3.212 | 0.010 | 4.00 |
| LSST+Euclid photometry | ASSOCIATION increment | 0.3760 | 0.3931 | | | |
| pointed spectroscopy (N=20) | FULL | 0.0022 | 0.0022 | 1.001 | 0.000 | 4.02 |
| pointed spectroscopy (N=20) | POPULATION only | 0.0390 | 0.1251 | 3.212 | 0.010 | 4.00 |
| pointed spectroscopy (N=20) | ASSOCIATION increment | 0.0022 | 0.0022 | | | |

Population share of the conditional h information (F_POP,hh / F_FULL,hh): GLADE+ today 0.9994; LSST+Euclid photometry 0.9894; pointed spectroscopy (N=20) 0.0031.

GLADE+ F_exp (h, κ, s) block: F_hh 659.3, F_κκ 43.90, F_ss 364.2, F_hκ -168.7, F_hs 118.5, F_κs -31.50; corr(h, κ) -0.992.

Census (mean over sets): GLADE+ today: catalogued hosts 0.02 %, empty 2.3 %, median K 401; LSST+Euclid photometry: catalogued hosts 71.97 %, empty 0.1 %, median K 22471; pointed spectroscopy (N=20): catalogued hosts 71.96 %, empty 0.0 %, median K 22480.

## Scenarios — seed62000 (K = 16 sets of N_T = 1545)

| scenario | information channel | σ_h,cond | σ_h,marg | R | R s.e. | smallest eig(F_exp+P) |
|---|---|---|---|---|---|---|
| GLADE+ today | FULL | 0.0389 | 0.1257 | 3.229 | 0.012 | 4.01 |
| GLADE+ today | POPULATION only | 0.0389 | 0.1257 | 3.229 | 0.012 | 4.00 |
| GLADE+ today | ASSOCIATION increment | — | 68.7155 | | | |
| LSST+Euclid photometry | FULL | 0.0388 | 0.1211 | 3.121 | 0.013 | 4.03 |
| LSST+Euclid photometry | POPULATION only | 0.0389 | 0.1257 | 3.229 | 0.012 | 4.00 |
| LSST+Euclid photometry | ASSOCIATION increment | 0.4985 | 0.4529 | | | |
| pointed spectroscopy (N=20) | FULL | 0.0021 | 0.0021 | 1.001 | 0.000 | 4.03 |
| pointed spectroscopy (N=20) | POPULATION only | 0.0389 | 0.1257 | 3.229 | 0.012 | 4.00 |
| pointed spectroscopy (N=20) | ASSOCIATION increment | 0.0021 | 0.0021 | | | |

Population share of the conditional h information (F_POP,hh / F_FULL,hh): GLADE+ today 1.0000; LSST+Euclid photometry 0.9939; pointed spectroscopy (N=20) 0.0029.

GLADE+ F_exp (h, κ, s) block: F_hh 659.7, F_κκ 45.18, F_ss 492.8, F_hκ -171.2, F_hs 119.2, F_κs -29.84; corr(h, κ) -0.992.

Census (mean over sets): GLADE+ today: catalogued hosts 0.01 %, empty 2.1 %, median K 413; LSST+Euclid photometry: catalogued hosts 67.52 %, empty 0.1 %, median K 23433; pointed spectroscopy (N=20): catalogued hosts 66.72 %, empty 0.0 %, median K 23387.

## Calibration (A1 item 5)

| table | κ₀ | z_max | P_det(d_L(3.0), heaviest M_z) | μ_hor c0, c1, c2 | σ_hor |
|---|---|---|---|---|---|
| seed61000 | -1.45 | 3.0 | 1.29e-16 | 1.363, -0.103, -1.3074 | 0.464 |
| seed62000 | -1.40 | 3.0 | 4.54e-18 | 1.266, -0.412, -0.8997 | 0.505 |

κ₀ is the exponent offset of p_pop ∝ (dV_c/dz)(1+z)^(κ₀+κ−1); the mock's own rate runs about (1+z)^1.3 (repo G7 note) — not reconciled (the read's open item).

## Robustness rows, seed61000 (A1 item 11; R at the registered priors unless named)

| scenario | row | σ_h,cond | σ_h,marg | R | smallest eig |
|---|---|---|---|---|---|
| GLADE+ today | N139_scaled | 0.1317 | 0.1849 | 1.404 | 3.798 |
| GLADE+ today | Om_free | 0.0389 | 0.1243 | 3.191 | 4.020 |
| GLADE+ today | priors_x0.5 | 0.0389 | 0.0741 | 1.903 | 15.684 |
| GLADE+ today | priors_x2 | 0.0389 | 0.1979 | 5.081 | 1.022 |
| LSST+Euclid photometry | N139_scaled | 0.1311 | 0.1833 | 1.398 | 3.830 |
| LSST+Euclid photometry | Om_free | 0.0388 | 0.1196 | 3.085 | 4.021 |
| LSST+Euclid photometry | priors_x0.5 | 0.0388 | 0.0730 | 1.884 | 16.004 |
| LSST+Euclid photometry | priors_x2 | 0.0388 | 0.1805 | 4.658 | 1.021 |
| pointed spectroscopy (N=20) | N139_scaled | 0.0074 | 0.0074 | 1.001 | 4.002 |
| pointed spectroscopy (N=20) | Om_free | 0.0022 | 0.0026 | 1.173 | 4.021 |
| pointed spectroscopy (N=20) | priors_x0.5 | 0.0022 | 0.0022 | 1.001 | 16.021 |
| pointed spectroscopy (N=20) | priors_x2 | 0.0022 | 0.0022 | 1.002 | 1.021 |

N139_scaled = F_exp × 139/N_T + P (never subset medians; erratum E-3).

## Redshift bins (additive per-bin expected information, true z)

| table | information channel | bin | events per set | σ_h,cond | σ_h,marg | R |
|---|---|---|---|---|---|---|
| seed61000 | POPULATION only | [0.0, 0.25) | 270 | 0.0606 | 0.1298 | 2.140 |
| seed61000 | POPULATION only | [0.25, 0.5) | 638 | 0.1264 | 0.1868 | 1.478 |
| seed61000 | POPULATION only | [0.5, 0.75) | 439 | 0.1189 | 0.1696 | 1.427 |
| seed61000 | POPULATION only | [0.75, inf) | 243 | 0.0628 | 0.1591 | 2.533 |
| seed61000 | FULL (GLADE+) | [0.0, 0.25) | 270 | 0.0606 | 0.1285 | 2.120 |
| seed61000 | FULL (GLADE+) | [0.25, 0.5) | 638 | 0.1264 | 0.1868 | 1.478 |
| seed61000 | FULL (GLADE+) | [0.5, 0.75) | 439 | 0.1189 | 0.1696 | 1.427 |
| seed61000 | FULL (GLADE+) | [0.75, inf) | 243 | 0.0628 | 0.1591 | 2.533 |
| seed62000 | POPULATION only | [0.0, 0.25) | 258 | 0.0619 | 0.1316 | 2.126 |
| seed62000 | POPULATION only | [0.25, 0.5) | 613 | 0.1255 | 0.1869 | 1.490 |
| seed62000 | POPULATION only | [0.5, 0.75) | 420 | 0.1248 | 0.1736 | 1.391 |
| seed62000 | POPULATION only | [0.75, inf) | 254 | 0.0607 | 0.1574 | 2.592 |
| seed62000 | FULL (GLADE+) | [0.0, 0.25) | 258 | 0.0619 | 0.1316 | 2.126 |
| seed62000 | FULL (GLADE+) | [0.25, 0.5) | 613 | 0.1255 | 0.1869 | 1.490 |
| seed62000 | FULL (GLADE+) | [0.5, 0.75) | 420 | 0.1248 | 0.1736 | 1.391 |
| seed62000 | FULL (GLADE+) | [0.75, inf) | 254 | 0.0607 | 0.1574 | 2.592 |

## Diagnostic row (A1 item 12, never decisive): observed information on the frozen table

| table | information channel | σ_h,cond | σ_h,marg | R | smallest eig(F_obs+P) |
|---|---|---|---|---|---|
| seed61000 | GLADE+ today | 0.0407 | — | — | -0.56 |
| seed61000 | POP | 0.0407 | — | — | -0.61 |
| seed62000 | GLADE+ today | 0.0397 | 0.2143 | 5.403 | 1.59 |
| seed62000 | POP | 0.0397 | 0.2143 | 5.403 | 1.59 |

## Mean per-event score, every cell (reported, never flagged outside the headline cell)

| table | cell | h | kappa | s | a | sig_rel | Om |
|---|---|---|---|---|---|---|---|
| seed61000 | POPULATION only | +0.76 | -0.78 | +1.45 | +0.00 | +0.00 | +0.81 |
| seed61000 | GLADE+ today FULL | +0.71 | -0.78 | +1.45 | -0.20 | -1.53 | +0.81 |
| seed61000 | LSST+Euclid photometry FULL | +0.83 | -0.78 | +1.45 | +0.70 | +0.42 | +0.83 |
| seed61000 | pointed spectroscopy (N=20) FULL | +0.32 | -0.78 | +1.45 | +0.80 | +1.05 | +0.91 |
| seed62000 | POPULATION only | -0.59 | +0.41 | +0.60 | +0.00 | +0.00 | -0.17 |
| seed62000 | GLADE+ today FULL | -0.59 | +0.41 | +0.60 | -0.58 | +0.71 | -0.17 |
| seed62000 | LSST+Euclid photometry FULL | -0.69 | +0.41 | +0.60 | +1.21 | +2.15 | -0.19 |
| seed62000 | pointed spectroscopy (N=20) FULL | -0.76 | +0.41 | +0.60 | -1.35 | -0.74 | -0.26 |

(entries are mean/s.e. of the pooled per-event score.)

Probe (LSST+Euclid, seed61000, seed 192299): one set 6 s, peak RSS 128 MB.


## A2 settle run (2026-12-10)

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md` (commit
`02d1dca4`, before any A2 number). GLADE+ today, FULL information channel, σ_κ = 0.5; K = 128 sets
per table with A1's seed sequence (sets 1–16 reproduce A1 bit for bit on both tables); g = (R_H −
R_OPG)/R_OPG; s.e.(g) from a paired bootstrap over sets (1,000 resamples, seed 192400). Output
`a2_settle/A2_SETTLE.json`, `a2_settle/A2_SETTLE.md`.

| table | K | R_OPG | R_H | g | s.e.(g) | corr(h, κ) OPG | corr(h, κ) H |
|---|---|---|---|---|---|---|---|
| seed61000 | 16 | 3.182 | 2.788 | −0.124 | 0.062 | −0.992 | −0.975 |
| seed61000 | 128 | 3.080 | 2.838 | −0.079 | 0.032 | −0.988 | −0.977 |
| seed62000 | 16 | 3.229 | 3.368 | +0.043 | 0.138 | −0.992 | −0.996 |
| seed62000 | 128 | 3.045 | 2.716 | −0.108 | 0.035 | −0.985 | −0.969 |

**Outcome (decided on seed61000 at K = 128): unsettled at K = 128.** |g| + 2 s.e. = 0.143 > 0.10 and
|g| − 2 s.e. = 0.014 ≤ 0.10. The seed62000 row (reported, never decides) is outside the
tolerance by less than one s.e. The verdict reads: **ABOVE (provisional); regularity tripped at
K = 16 (A1), unsettled at K = 128 (A2).** The A1 rule and the headline R_GLADE are untouched.

Consistency row (K = 128 R_OPG beside the K = 16 headline): 3.080 ± 0.099 (seed61000), 3.045 ±
0.151 (seed62000), against the headline 3.182 ± 0.025 and 3.229 ± 0.012. The K = 128 bootstrap
s.e. implies about 0.28 at K = 16, so the K = 16 bootstrap understated the Monte Carlo error of R.
Even at that size, R − 2 s.e. ≈ 2.6 stays far above the 1.30 line.

Not registered, an observation only: at K = 128, g is negative on both tables, at 2.4 and 3.1
s.e. The Hessian gives R about 8–11 % below the OPG, with a weaker h–κ correlation. That pattern
looks systematic rather than noise; the σ_dL link (A1 item 3) is the registered candidate.
