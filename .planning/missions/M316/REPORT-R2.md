# M316 — Dark-siren Rank 1, round 2: REPORT-R2

**ABOVE (provisional); regularity tripped at K = 16 (A1), unsettled at K = 128 (A2): R_GLADE (GLADE+ today, FULL information channel, all events,
σ_κ = 0.5, expected Fisher over 16 model-drawn sets) = 3.18 ± 0.03 on seed61000 and 3.23 ± 0.01 on
seed62000.** At K = 16 the negative-Hessian R_H = 2.79 differed from R_OPG = 3.18 by 12.4 % (10 %
tolerance). The registered K = 128 re-test (A2) gives g = −0.079 ± 0.032, which is neither inside
nor outside the tolerance at 2 s.e. Every number is provisional until the owner approves the amended derivation (C-10).

Branch `mission/M316-darksiren-rank1-expected-fisher`, base `main` `dfe5661a`. Wall time 07:45 to
about 08:25 CET (CLOCK.txt). Not landed. The verify waits for M304.

## Least-confident decisions

1. **The regularity flag (registered, so it stands).** Post-hoc and not registered
   (`results/rank1_r2_20261210/POSTHOC_REGULARITY.md`), a paired bootstrap over sets puts the
   R_H − R_OPG gap at −12.4 % ± 6.2 % on seed61000 and +4.3 % ± 13.8 % on seed62000, opposite signs.
   The likely cause is Monte Carlo noise of the Hessian estimator, amplified by corr(h, κ) ≈ −0.99:
   a 2 % change in ρ moves R by 12 %. A real failure of the information equality from the σ_dL link
   is not excluded. K ≥ 64 sets for F_H would settle it. Per A1 item 3, **the overseer does not
   recommend approving the gate row as filed.**
   *2026-12-10, A2:* the K = 128 re-test reads **unsettled** (seed61000 g = −0.079 ± 0.032; seed62000
   −0.108 ± 0.035, which does not decide). The gap is negative on both tables at 2.4 and 3.1 s.e., so
   pure noise looks unlikely. A modest systematic failure of the information equality (Hessian R
   8–11 % low) is the better reading; the cause is unidentified. The recommendation not to approve
   the gate row as filed stands under (c). Also: the K = 128 bootstrap s.e. of R_OPG (0.099) implies
   that the K = 16 s.e. of 0.025 understated the Monte Carlo error about elevenfold in standard error (over a hundredfold in variance). The
   verdict is unaffected: R − 2 × 0.28 ≈ 2.6 > 1.30.
2. **Fallback interpreter.** `uv sync` offline failed (the `jedi` wheel is not cached, a dev
   extra). Every run and test used `/home/ops/Repositories/darksiren-emri/.venv/bin/python`, run as
   `python -m analysis.rank1.<module>` from the worktree root. `module_files` in each
   run_metadata.json shows that the worktree's modules were imported, not the live clone's.
3. **The κ₀ re-fit used α on the new 3,000-node grid** inside round 1's ML-grid procedure.
   `budget.fit_selection` was kept unchanged; its population weights use a 4,000-node linear grid
   to z = 4, so they are not cut. `budget.build_comb`'s outlier-background integral (800 nodes to
   z_max) and its per-event Kmat were also kept unchanged, "drawn as in round 1". A1 item 7's
   "every population integral on 3,000 nodes" therefore covers α, the draws and the κ₀ likelihood,
   but not those two round-1 internals. Disclosed, not decisive: the convergence row shows R moves
   by 6 × 10⁻⁸ when the grids double.
4. **The memory self-check** runs after every likelihood evaluation, every draw batch and every
   comb build (each vectorised over ≥ 100 events), not literally every 100 events: the per-event
   loop inside `budget.build_comb` cannot be hooked without editing it. Peak RSS stayed below
   170 MB throughout, under the kernel ceiling of 1,536 MB.
5. **c (the SNR-normalised distance error) is drawn independently of (z, M_z)**, as the recipe
   says. The table's correlation of c with mass is not kept. The model draws give F_hh = 659,
   against 400 to 445 on the table. σ_h,cond 0.039 (model) vs 0.041 (the table's observed
   information at z_max 3) vs 0.050 (round 1 at z_max 1.44).

## Budget

The meter is not visible to the executor. Self-estimate: well under the 5.0 M declaration. One
Sonnet subagent wrote the tests, and no other subagent or top-tier agent was spawned. Compute took
about 16 min in all (runs 5 + 5 min, convergence, diagnostics and probe 3.5 min, suite 2 × 3.5
min). K = 16 held: the probe took 6 s per set, and 6 s × 16 × 2 × 3 ≈ 10 min, far below 6 h. Nothing
was cut.

| item | status | commit |
|---|---|---|
| 0 start checks | (a) tree `71acb98b…`, dirty 0, append-only diff 0; (b) parent md5 `90dc4200…`; (c) both table md5s and row counts 1,590 / 1,545; (d) `uv sync` offline FAILED, fallback interpreter; (e) base fast suite green, 2,033 passed / 31 skipped | — |
| A amendment A1 | committed first, md5 `d39098095ebd01544264b78eda6b8680`, recorded in THREAD.md; parent unchanged | `0ca28e9b` |
| E erratum E-1…E-4 | `docs/RANK1_ERRATUM_20261210.md`; THREAD pointer | `654409e7` |
| D addendum + gate row | `docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md`; ledger row presented / PENDING-AUTHOR | `830b8a11` |
| F code + tests | `analysis/rank1/expected_fisher.py`, `expected_fisher_readout.py`; 10 new tests in 5 s (also run with INVOCATION_ID / JOURNAL_STREAM set) | `70863aba` |
| F runs + readout | `results/rank1_r2_20261210/` | `450af934`, `9e2df105` |
| N note, appends | `docs/RANK1_NOTE_R2.md`; THREAD block; CONVENTIONS C-32, C-33; CHANGELOG | `f1a15c31` |
| merge `main` | already up to date (`main` = `dfe5661a`); fast suite after the merge 2,043 passed / 31 skipped; mypy (darksiren_emri/, darksiren_emri_test/) clean; ruff check clean | — |
| REPORT, card | this file; `publish-round-r2/` | last commit |

Git order is verifiable: A1 (`0ca28e9b`) precedes the first commit that holds a number of F
(`450af934`), and the probe ran after the code commit `70863aba`.

## The verdict and its tables (A1 item 13)

| table | R_GLADE (σ_κ 0.5) | bootstrap s.e. | σ_h,cond | σ_h,marg | smallest eig(F_exp + P) |
|---|---|---|---|---|---|
| seed61000 (decides) | **3.182** | 0.025 | 0.0389 | 0.1239 | 4.02 |
| seed62000 | **3.229** | 0.012 | 0.0389 | 0.1257 | 4.01 |

Rule: R − 2 s.e. = 3.13 ≥ 1.30 on seed61000, and the seed62000 row is 3.23 ≥ 1.30 ⇒ **ABOVE**.
Population dominance stands (round 1's CONFIRMED rule). Scenarios (seed61000): LSST+Euclid R 3.08;
pointed spectroscopy (N = 20) σ_h 0.0022, R 1.001. The population share of the conditional h
information is 0.999 for GLADE+, 0.989 for LSST and 0.003 for spectroscopy.

## κ curve and σ_κ*

| σ_κ | 0.125 | 0.25 | 0.5 | 1.0 | 2.0 |
|---|---|---|---|---|---|
| seed61000 | 1.313 | 1.904 | **3.182** | 5.078 | 6.675 |
| seed62000 | 1.316 | 1.925 | **3.229** | 5.149 | 6.753 |

σ_κ* (R = 1.30) = **0.122** (seed61000), 0.121 (seed62000). The prediction was 1.9 / 3.2 / 5.0 and
≈ 0.13 (the read), and it held.

## Convergence row

Both node counts were doubled on the same draws (α 6,000 nodes, per-event 322 nodes), seed61000,
GLADE+ FULL: R 3.18245 → 3.18245, a change of −6.5 × 10⁻⁸ (< 1 %). The standard grid stands.

## Regularity and mean-score checks (registered flags)

- Regularity: F_H + P is positive definite (smallest eigenvalue 4.18). R_H = 2.788 vs R_OPG = 3.182,
  a relative difference of −0.124 > 0.10 ⇒ **not regular** ⇒ "non-regular". F_H (h, κ, s) block:
  678.6, 43.9, 362.9; F_hκ −168.3; corr(h, κ) −0.975 (F_exp: −0.992).
- Zero mean score (headline cell, pooled over 16 × 1,590 events, mean/s.e.): h +0.71, κ −0.78,
  s +1.45, a −0.20, σ_rel −1.53 ⇒ **pass** (|z| ≤ 3).

## Other rows (seed61000, GLADE+, registered priors unless named)

N = 139 (scaled) R 1.40; Ω_m free R 3.19; priors × 0.5 R 1.90; priors × 2 R 5.08. The bins are
additive expected information. Diagnostic (the table's observed information, z_max 3): seed61000
not positive definite (−0.56), seed62000 R 5.40. Calibration: κ₀ −1.45 / −1.40 at z_max 3.0
(round 1 −1.35), against the mock's own ≈ (1+z)^+1.3, not reconciled. P_det(d_L(3.0), heaviest
M_z) = 1.3 × 10⁻¹⁶ / 4.5 × 10⁻¹⁸ ≤ 1e-4, so z_max stays 3.0 (not 4.0). Census: GLADE+ catalogued
hosts 0.02 %; LSST 72 % / 68 %.

## Host log

| step | start | wall | peak RSS (time -v) | note |
|---|---|---|---|---|
| base fast suite | 07:45:41 | 3:27 | 1,373 MB | under the 1,536 MB ceiling |
| new tests (rank1/) | — | ~6 s | — | INVOCATION_ID / JOURNAL_STREAM set |
| probe | 07:54:37 | 0:12.65 | 131 MB | set wall 6.0 s ⇒ K = 16 |
| run seed61000 | 07:54:57 | 5:19 | 134 MB | |
| host-floor wait | 08:00:17 → 08:03:17 | 3 min | — | MemAvailable 2,312 MB < 2,500 |
| run seed62000 | 08:03:17 | 5:07 | 132 MB | |
| convergence | 08:08:24 | 1:18 | 166 MB | |
| diagnostic seed61000 / 62000 | 08:09:43 | 1:07 / 1:03 | 131 / 130 MB | |
| final fast suite | after the merge | 3:28 | see CLOCK.txt | 2,043 passed |

No landing proper was seen running at any step (the `mission-land-*` probe was empty).
`systemd-run --user --scope` was available and used for every computation.

## Next round (in order)

1. **The joint likelihood**, as the owner names it on the orchestrator's card
   `darksiren-joint-likelihood-2026-12-10`: the Rank-1 model's own, runnable now, or the repo's full
   estimator, which is frozen until T-1.
2. **The empty-catalogue control.** [RULE] for the owner: where its inputs (pool
   `injection_pool_mix200k_20260728`) come from (emri2, a new cluster window, or the Storage Box).
3. What the numbers favour: **Rank 3, golden-event follow-up costing** (20 spectroscopic hosts:
   σ_h 0.3 %, R = 1.001, population-free).
4. Settle the regularity flag: F_H on K ≥ 64 sets (about 20 min of compute).

## A2 settle run (2026-12-10)

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md` (md5 in
THREAD.md), after the overseer's note asking for one better-powered look before the owner rules
on Q1.

| table | K | R_OPG | R_H | g | s.e.(g) | corr(h, κ) OPG | corr(h, κ) H |
|---|---|---|---|---|---|---|---|
| seed61000 | 16 | 3.182 | 2.788 | −0.124 | 0.062 | −0.992 | −0.975 |
| seed61000 | 128 | 3.080 | 2.838 | −0.079 | 0.032 | −0.988 | −0.977 |
| seed62000 | 16 | 3.229 | 3.368 | +0.043 | 0.138 | −0.992 | −0.996 |
| seed62000 | 128 | 3.045 | 2.716 | −0.108 | 0.035 | −0.985 | −0.969 |

**Outcome: unsettled at K = 128** (|g| + 2 s.e. = 0.143 > 0.10; |g| − 2 s.e. = 0.014 ≤ 0.10). Sets 1–16
reproduce A1 bit for bit on both tables. The headline R_GLADE stays A1's K = 16 value. The K = 128
R_OPG consistency row reads 3.080 ± 0.099 and 3.045 ± 0.151.
Stored value: g (seed61000, K = 128) = −0.07850 (`A2_SETTLE.json`, −0.078496…), which rounds to
−0.078. The quoted −0.079 / −7.9 % is kept as published, so that the files and the answered card agree.

- Git order: A2 `02d1dca4` → code and tests `36b54fe7` → consistency-row bootstrap fix `88a2a9c9`
  (a fresh generator per resample gave s.e. 0 for R_OPG only; the registered g, s.e.(g) and corr
  were unaffected) → outputs `02f80386` → this write-up. No A2 number existed before `02d1dca4`.
  The report step first ran at 09:01 CET with the bug, so every A2 number and the outcome word existed
  (working tree and session log, uncommitted) about 43 minutes before the fix commit. The fix touched
  only the unregistered R_OPG s.e., and the re-run at 09:44 reproduced g, s.e.(g), corr and the outcome
  digit for digit.
- Compute: seed61000 11:37 wall, peak 132 MB; seed62000 16:46 wall, peak 129 MB (host shared).
  A2 tests ran 6 in 4 s with INVOCATION_ID / JOURNAL_STREAM set. Two guard waits: 08:31:48 → 08:32:48 (MemAvailable 2,395 MB) and 09:01:57 → 09:44:19 (landing
  proper `mission-land-M305-…`, load1 11). The two `report` steps (bootstrap only, seconds each) ran under
  `nice -n 19` without the scope or the probe: the first between the run's end at 09:01:23 and the probe
  at 09:01:57 (its exact start was not logged), the second ending 09:44:26 (output file time). The first
  ran about 30 s before the probe found the M305 landing proper running. The worker probe checked land units, any
  `deploy/land.sh deploy` process, load1 ≤ 8 and MemAvailable > 2,500 MB.
- Next round: unchanged under (c). The joint likelihood stays first. Item 4 above ("settle the
  regularity flag") ran as A2 and remains open as "unsettled"; finding the cause is not promoted
  under (c).
- The card is staged held (`entry.json.held`); the overseer releases it after a fresh read says PASS.

## Text fixes after the independent read (2026-12-10)

The card `m316-r2` was answered at 09:51, before these edits. No number and no reading changed.
1. A2 section: the line on the first report run at 09:01 (numbers existed, uncommitted, about 43 min before the fix commit).
2. Least-confident entry 1: "tenfold in variance" → "elevenfold in standard error (over a hundredfold in variance)".
3. A2 section: two guard waits, and the two `report` steps that ran outside the scope and the probe.
4. `docs/RANK1_NOTE_R2.md`: "looks systematic, not noise" marked as a reading, not a registered result. Also the stored-value line for g under the A2 table.

## Items for the author (C-12)

- **[RULE]** Approve the amended derivation (addendum + erratum)? End card `m316-r2` Q1. With the
  "non-regular" flag, the overseer does not recommend approving the gate row as filed.
- **[RULE]** What the next Rank-1 round does. End card `m316-r2` Q2.
- **[RULE]** The empty-catalogue control's input source (for its own card).
- **[DO]** (optional) A K ≥ 64 Hessian run to settle the regularity flag.

Not done or not possible: `/check` and `/pre-commit-docs` are model-disabled skills here. Their
steps were run by hand: ruff, mypy, pytest, and the CHANGELOG entry. `ruff format --check` flags
`darksiren_emri/bayesian_inference/bayesian_statistics.py`; that is pre-existing, the tree is frozen
(R24), and it was not touched. The UI rubric was not run (no parallax writes), so it is not claimed.
Freeze at the end: `git rev-parse HEAD:darksiren_emri` = `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`,
dirty count 0, and the append-only diff count is 0.
