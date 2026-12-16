FINISHED. M342 round 1: golden events.

**Headline (provisional, mock-internal).** Precision word: **BUYS PRECISION**. Calibration word: **UNDEFINED**.
With 20 golden hosts on the GLADE+-today base, σ_h,marg is 0.00231 (0.32 % of H₀) and R is 1.0016, from the
expected Fisher. On the seed61000 table the joint fit gives h = 0.7264 ± 0.0037, so P = −0.97 and P_LR = −0.97
from the truth 0.73. P on 32 model-drawn sets runs from −1.07 to +2.03 (2.5–97.5 %).

For comparison: round 2's 0.0022 (LSST base), round 3's dark-only MAP h 0.366, M329's settled 0.376 ± 0.042.

**Why the calibration word is UNDEFINED.** One registered rule fired: the grid check fails on the doubled grid
too. It compares ln L on finer and wider grids at h = 0.5, 0.73 and 1.0. At 0.73 they agree to 5 × 10⁻⁶ nat. At
0.5 and 1.0 they differ by about 300 nat, because 12 to 16 of the 20 golden events sit on the landed code's
1e-300 floor. Those points are over 60 s.d. from the fit. No other registered rule fired; read without
the grid rule, the others give CALIBRATED ON THIS TABLE. That is not the registered word, and I did not change the rule.

The owner's thresholds, "Use these three", were used as written: 0.022, 1.30 and 3.

## Least-confident decisions

| # | taken | alternative | what would change my mind |
|---|---|---|---|
| 1 | The grid rule applied as written, though I expected trouble: the registration names it as the main risk of UNDEFINED | a golden-specific z-grid in D5 before any number; not done, because D3's estimator was to stay unchanged | a ruling on where the check should be asked |
| 2 | After that failure I added a grid comparison around the fit, not registered and never deciding. The doubled grid holds to 10⁻⁵ nat out to ± 40 s.d. | leave it out | nothing; it is labelled in the read-out |
| 3 | Round 2's check uses the first 16 of the 64 sets, because round 2 used 16. Over 64 sets the same cell reads 0.00229, 5 % higher | compare the 64-set mean, which would miss 1 % from sampling alone | the overseer reading the check as the 64-set mean |
| 4 | Frozen-table rows use round 2's calibration and the mean of 8 noise seeds; the page leaves this open | one noise seed | a verifier number more than 1 % from 0.003718 (conditional) or 0.003734 (marginal) |

## What the result does not say

- **The population misfit is still there.** With golden hosts, the mass-function slope s is +0.77 on seed61000
  (fiducial −0.43). On seed62000 it sits on its prior bound, +1.07. The hosts fix h; they do not make the table
  look like the model. R_Lap on seed61000 (1.0047) is above the model band (1.0011 to 1.0026).
- **The real table is less precise than the model draws:** 0.0037 (0.51 %) against 0.0023 (0.32 %).
- **The golden events are very near:** z 0.016 to 0.067 on seed61000. Host redshifts carry 300 km/s of independent
  scatter; shared bulk flows and wrong hosts are not modelled.
- Nothing here covers telescope hours, the cause of the misfit, or real data.

## Budget

Declared 3.4 M, cap 4.3 M. Meter: 215 k before R, 259 k before D5, 396 k before item 1, 491 k before item 2,
618 k at the band, 896 k at 12:57, 1.05 M when the runs ended, **1.08 M at 13:29** before this report. Wall 2 h 30 min.

## Items

| item | state | commit |
|---|---|---|
| 0 start checks, owner's three answers | all pass | `3fe3ac2a` |
| R registration, before any number | md5 `e27fe6e19fa898806fbc3ca052d141a7`; Rank-1 parent and A1–A4 unchanged | `3d8a4b7c` |
| D5 addendum, PENDING-AUTHOR row, THREAD pointer | before any code | `e38d8bfb` |
| 1 code and tests | 9 new tests, none runs a MAP | `ccfa5082` |
| 1 precision rows | reproduction check holds: both ratios 1.000000 | `2f9e15c2` |
| 2 bit check, probe, grid check | bit check holds on both bases; grid check fails | `2f9e15c2` |
| 2 seed61000 fit, golden-only fit, profile pull | done | `e9bcb2b9` |
| 2 band (32 sets), seed62000, read-out | done, nothing cut | `6d5544bc`, `11ad8451` |
| N THREAD block | done | `11ad8451` |
| N report and card | done | this commit |

## Precision: the curve (GLADE+ base, expected Fisher, 64 sets)

| N | σ_h,cond | σ_h,marg | % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.03861 | 0.11505 | 15.76 | 2.980 |
| 5 | 0.00590 | 0.00596 | 0.82 | 1.010 |
| 10 | 0.00369 | 0.00370 | 0.51 | 1.004 |
| **20** | **0.00231** | **0.00231** | **0.32** | **1.0016** |
| 40 | 0.00143 | 0.00143 | 0.20 | 1.0004 |

The LSST base and the frozen-table rows are in `results/rank3_r1_20261216/GOLDEN_READOUT.md`. Ranking from observed
quantities only picks the same 20 events on both tables.

## Calibration: the joint fit (doubled grid, exact C)

| data | h_MAP | s.d. marg | R_Lap | P | s | starts |
|---|---|---|---|---|---|---|
| seed61000 | 0.7264 | 0.0037 | 1.0047 | −0.97 | +0.77 | agree |
| seed61000, golden events alone | 0.7275 | 0.0037 | 1.0000 | −0.66 | −0.05 | agree |
| seed62000 | 0.7304 | 0.0031 | 1.0031 | +0.12 | +1.07 | differ by 0.0005 in h; s at its prior bound |

## Predictions against results

They held on the precision word, R, the 20-event overlap, the standard grid's failure, h_MAP and the pulls. Missed:
σ_h,cond at N = 5 is 0.0059 (predicted about 0.004), and at N = 40 it is 0.0014 (predicted about 0.002). "As
seed61000" missed for seed62000, where the starts differ and s hits its bound.

## Runs and host

- 77 chunks, longest 437 s, none killed, none re-run, peak 308 MB. First start 11:14, last end 13:21:
  2 h 07 min elapsed, against the 4 h stop.
  - Correction 2026-12-16 14:34 CET (overseer, finding W4 of the fresh read): the peak was 418 MB (418456 kB, the `local_grid` chunk, `CLOCK.txt:318`), not 308 MB. 308 MB is the highest of the other 76 chunks. The fresh read gives the memory limit as 1536 MB; no rule was touched and no number of the result depends on it.
- The overseer paused new chunks from 12:57 to 13:05 and from 13:14 to 13:20. No running chunk was killed, as asked.
- Every command, start time, seed, limit, wait and MemAvailable is in `CLOCK.txt`. No command was refused.
- One slip of mine: a read-only shell command hung on an empty `cat`; I stopped it. It touched no chunk.
- No helper agent was used, so the read-out had no second pair of eyes before the fresh check.

## Close-out checks

- `main` (`a2cdfd8a`) is already in the branch, so there was nothing to merge.
- Fast suite: 2,089 passed, 31 skipped. The new tests pass again with the precheck variables. `ruff` and `mypy` clean.
- Freeze tree `71acb98b…`, dirty count 0. Against `main`: added files, plus appends to THREAD.md (12 lines) and the
  ledger (1 row), no line removed. CONVENTIONS.md and CHANGELOG.md untouched.

## For the verifier

The fits use the doubled grid: 321 nodes, width 2 (`Data.nz`, `Data.width`), `exact_C = True`. Golden rows of seed61000,
in rank order: 1536, 889, 118, 43, 298, 656, 50, 44, 1247, 1574, 1202, 900, 1513, 18, 1030, 1310, 189, 211, 883, 1036.

## For the author

- **[RULE]** Approve the method addendum D5: card `m342-r1`, Q1. Until then every number here is provisional.
- **[RULE]** Where the grid check is asked for golden hosts. A check within ± 10 s.d. of the fit would test the
  region that decides the answer. It needs a dated amendment and a re-read; it cannot change this round's word. Not on the card.
- **[DO]** The misfit diagnosis is still open. Golden hosts bypass it for h and do not explain it.
