# PREREGISTRATION — Rank 1, amendment A2 (round 2: the regularity settle run)

*Mission M316, written 2026-12-10, after REPORT-R2 was filed (commit `2f5cab07`) and **before any
number of the settle run existed** in a file, a log or a commit (C-14). It amends
`PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md` (md5 `d39098095ebd01544264b78eda6b8680`) and its
parent `PREREGISTRATION_RANK1.md` (md5 `90dc4200f95f82c8a64b26f302f739c6`); both stay byte-identical.
This file is never edited after its commit; its md5 is recorded in `.planning/research/THREAD.md`.
Authority: the overseer's note of 2026-12-10 ("a bounded follow-on inside round 2 … settle the
regularity flag with one registered re-test"). It fixes the items below **and nothing else**; every
other A1 rule stands.*

## 1. Why

A1's registered regularity check (A1 item 3) tripped at K = 16 on seed61000: R_H = 2.788 vs
R_OPG = 3.182, g = −0.124 against a 10 % tolerance. A post-hoc paired bootstrap (not registered,
`results/rank1_r2_20261210/POSTHOC_REGULARITY.md`) put the standard error of g at 0.062 (seed61000)
and 0.138 (seed62000). At K = 16 the check cannot tell Monte Carlo noise from a real failure of the
information equality. **These K = 16 values were known when this file was written.**

## 2. K and the sets

- **K = 128** model-drawn sets per table, drawn with A1's generator and seed sequence
  (`analysis/rank1/expected_fisher.py:run_set`, seed = A1's block base + k, k = 0…127:
  192200–192327 for seed61000, 192300–192427 for seed62000). Sets 1–16 are therefore A1's sets.
  The settle run computes only the GLADE+ today channel. Its comb generator is spawned
  independently of the other channels, so the GLADE+ scores of sets 1–16 reproduce A1's bit for
  bit. This is checked, and a mismatch is reported as a defect before any reading.
- **Disclosed overlap:** seeds 192300–192327 serve both seed61000 (k = 100…127) and seed62000
  (k = 0…27). The two tables have different calibrations (κ₀, horizon), so the draws differ, but
  they share random-number streams. Within a table the sets stay independent. The seed62000 row
  never decides.
- **Timing basis:** the A1 probe took 6.0 s per set (one comb channel, scores and Hessian), so 128
  sets take ≈ 13 min per table, under the 60 min limit. One K, fixed here. No second look and no
  stopping early on a result. If a run stops on memory or a host guard, it is re-planned in pieces
  with the same seeds, never with a different K.

## 3. What is computed (FULL information channel, GLADE+ today, σ_κ = 0.5, A1's priors)

On both tables, at K = 16 (sets 1–16) and K = 128:
- F_OPG = mean over sets of `budget.fisher_opg` (A1 item 2) and F_H = mean over sets of the negative
  Hessian (A1 item 3), on the same sets;
- R_OPG and R_H as A1 defines them (`budget.sigmas`, priors of A1 item 8);
- **g = (R_H − R_OPG)/R_OPG**;
- **s.e.(g)**: a paired bootstrap over sets, 1,000 resamples, `numpy.random.default_rng(192400)`,
  indices `rng.integers(0, K, K)`, with R_H and R_OPG recomputed on the same resample (the
  post-hoc file's bootstrap, now registered);
- corr(h, κ) = F_hκ/√(F_hh F_κκ) in F_H and in F_OPG.

## 4. The reading (decided on seed61000 at K = 128, as in A1)

- **(a)** |g| + 2 s.e. ≤ 0.10 → **"regular at K = 128"**;
- **(b)** |g| − 2 s.e. > 0.10 → **"non-regular, confirmed at K = 128"**;
- **(c)** anything else → **"unsettled at K = 128"**.

The seed62000 row is reported beside it and never decides.

## 5. What each outcome changes

- **The A1 verdict rule (ABOVE / BELOW / STRADDLES / UNDEFINED, the 1.30 line) is not touched by A2
  in any outcome.**
- A1's K = 16 trip stays on record wherever the verdict is stated. The wording is **"ABOVE
  (provisional); regularity tripped at K = 16 (A1), <outcome> (A2)"**.
- Under (a), the sentence "the overseer does not recommend approving the gate row as filed" no longer
  applies; it is replaced by the plain facts. Under (b) and (c) it stands.
- Under (b), "find the cause in the σ_dL link" becomes item 1 of the next round's proposal, ahead of
  the joint likelihood, as a proposal for the owner to rule on.
- **The R_GLADE headline value does not change.** It stays A1's K = 16 expected Fisher (3.182 ±
  0.025 / 3.229 ± 0.012). The K = 128 R_OPG is reported beside it as a consistency row.

## 6. Provisional

Every number stays provisional until the owner approves the amended derivation (C-10).
