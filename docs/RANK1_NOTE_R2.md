# Rank 1, round 2 — what the expected Fisher says (mission M316, 2026-12-10)

*Every number here is provisional until the owner approves the amended derivation
(`docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md`, C-10, end card `m316-r2`
Q1). Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md`
(committed before any number). Readout: `results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md`.
Corrections to round 1: `docs/RANK1_ERRATUM_20261210.md`. Round 1's note `docs/RANK1_NOTE.md` stays
as landed.*

## The question

Ruling 3 (2026-11-10): the goal is what LISA EMRIs teach us, with H₀ as one output. Rank 1 asks how
much of the H₀ information in this mock survives when the population (rate evolution κ, mass slope
s) and the black-hole–galaxy relation (a, σ_rel) are left free at their registered priors. The
number is R_GLADE = σ_h,marg / σ_h,cond in the GLADE+-today scenario. The 2026-11-10 reviewer's line
is 1.30: below it, H-MTC-popdom (population dominance) is refuted.

## The answer

**ABOVE (provisional); regularity tripped at K = 16 (A1), unsettled at K = 128 (A2).** R_GLADE (FULL information channel, all events, σ_κ = 0.5) =
**3.18 ± 0.03** on seed61000 and **3.23 ± 0.01** on seed62000. The ± is the bootstrap s.e. over 16
model-drawn sets: the Monte Carlo error of the expectation, not data noise. Population dominance
stands by the registered rule. "Non-regular" is the registered regularity flag. On seed61000 the
negative-Hessian mean gives R_H = 2.79 against R_OPG = 3.18, a gap of 12.4 % against a 10 %
tolerance. The flag does not change the word, and this note does not bury it. A post-hoc paired
bootstrap puts the gap at about 2 s.e. on seed61000 and +4 % (0.3 s.e.) on seed62000
(`results/rank1_r2_20261210/POSTHOC_REGULARITY.md`, not registered). The cause is the h–κ
correlation of −0.99: a 2 % change in it moves R by 12 %. The zero-mean-score check passes on all
five parameters (|mean/s.e.| ≤ 1.53), and the grid has converged: doubling both node counts changes
R by 6 × 10⁻⁸.

| scenario (seed61000) | σ_h,cond | σ_h,marg | R | population share of the conditional h information |
|---|---|---|---|---|
| **GLADE+ today** | 0.039 (5.3 %) | 0.124 (17 %) | **3.18 ± 0.03** | 0.999 |
| LSST+Euclid photometry | 0.039 | 0.119 | 3.08 ± 0.01 | 0.989 |
| pointed spectroscopy (N = 20) | 0.0022 (0.3 %) | 0.0022 | 1.001 | 0.003 |

seed62000 agrees: GLADE+ 0.039 / 0.126 / 3.23; LSST 3.12; spectroscopy 0.0021, R 1.001.

**A2 settle run (2026-12-10).** A registered re-test with K = 128 sets gives g = (R_H − R_OPG)/R_OPG
= −0.079 ± 0.032 on seed61000 and −0.108 ± 0.035 on seed62000. By the A2 rule that is
**unsettled**: the gap cannot be shown to be inside or outside the 10 % tolerance. It is negative on
both tables. The Hessian reads R about 8–11 % lower; as a reading, not a registered result, that looks systematic rather than noise. The
verdict and the headline do not move: R_H ≈ 2.7–2.8 is still far above 1.30. The K = 128 R_OPG is
3.08 ± 0.10 / 3.05 ± 0.15; the K = 16 s.e. of 0.025 understated the Monte Carlo error.

## How much of R the κ prior decides

| σ_κ | 0.125 | 0.25 | **0.5** | 1.0 | 2.0 |
|---|---|---|---|---|---|
| R_GLADE, seed61000 | 1.31 | 1.90 | **3.18** | 5.08 | 6.68 |
| R_GLADE, seed62000 | 1.32 | 1.93 | **3.23** | 5.15 | 6.75 |

R crosses 1.30 at **σ_κ* = 0.122** (seed61000; 0.121 on seed62000). The data alone pin κ to about
1/√F_κκ ≈ 0.15, and h and κ are correlated at −0.992. The kill line therefore mostly tests whether
the rate-evolution prior is wider than ≈ 0.12. Any honest prior on the EMRI rate evolution is wider
than that: the registered 0.5 was already called "uncertain at O(1)". With all priors halved, R is
1.90. With all priors doubled, it is 5.08. Freeing Ω_m (prior 0.02) changes R by < 0.3 %. The
N = 139 row, now computed only by scaling (F_exp × 139/N + P), gives R = 1.40. It is defined but
small, because at 139 events the data pin κ no better than the prior does.

These are the values the independent read of 2026-12-09 had already computed (R 3.26 / 3.24; 1.9,
3.2, 5.0; σ_κ* ≈ 0.13). This round is a registered re-run with distance-dependent errors and its own
checks, not a blind test.

## What it does and does not license

It is **mock-internal**: the frozen 2026-07-29 tables, kludge AAK waveforms, and detector-frame
μ_z = 10 for every event (C-31). It is a **Fisher** forecast: local and Gaussian, the information the
calibrated *model* expects. It is not a posterior and not the information in the table. The
diagnostic row, observed information on the frozen table with the new z range, is still not
positive definite on seed61000 (smallest eigenvalue −0.56) and gives R = 5.4 on seed62000. So round
1's observation stands: the table and the model differ, and misfit remains a second cause. Round 2
does not resolve that; it changes the estimator the verdict is read from, as registered. The model
choices are shared with round 1 and with the read: the population form, the horizon recipe and
κ₀ = −1.45 / −1.40 (the mock's own rate is about (1+z)^+1.3; not reconciled). So is the **GLADE+
reading** (mass-weighted completeness, flat beyond 796 Mpc), which gives about 0.02 % catalogued
hosts against 4.8 % in the mock. "GLADE+ adds no association information" rests on that reading.

## What comes next

- **The joint likelihood** is its own round. It waits for the owner's answer on which likelihood he
  meant (card `darksiren-joint-likelihood-2026-12-10`). The numbers do not change that order. With
  the population free, the H₀ information is set by the κ prior, and a joint likelihood alone cannot
  break the h–κ degeneracy.
- **The numbers favour golden events (Rank 3).** Twenty spectroscopic hosts give σ_h = 0.0022
  (0.3 %) with R = 1.001: their information does not depend on the population. They carry 99.7 % of
  the conditional information in that scenario. Rank 2 (the reverse problem) gets no support here.
- **The empty-catalogue control** is not run (its inputs, pool `mix200k_20260728`, are not on this
  host; their source is unruled). It stays named.
- **Open items carried from the read:** the F_hh gap (round-1 table 400 against 442/445 re-derived;
  round-2 model draws 659, Hessian 679). κ₀ against the mock's rate. The shared GLADE+ reading. New
  from this round: the regularity flag, to settle with K ≥ 64 sets for F_H.
