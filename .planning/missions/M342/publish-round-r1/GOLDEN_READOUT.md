# Golden events — read-out (Rank 3, round 1, M342)

**Precision word: BUYS PRECISION. Calibration word: UNDEFINED.** σ_h,marg(20) = 0.00231 (0.32 % of H₀), R(20) = 1.0016, from the expected Fisher on the GLADE+-today base. Every number is provisional until the owner approves D5, and mock-internal.

Why UNDEFINED, by the registered rule: the grid check fails on the doubled grid too.

## Reproduction check (item 1)

- Round 1, frozen table, N = 20, LSST base: 0.0037225 against the stored 0.0037225; ratio 1.000000.
- Round 2, expected Fisher, K = 16: 0.0021753 against the stored 0.0021753; ratio 1.000000.

## Expected Fisher, 64 model-drawn sets (± bootstrap s.e.); N = 20 decides

Base GLADE+ today:

| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.03861 ± 0.00040 | 0.11505 ± 0.00801 | 15.76 | 2.9797 ± 0.1781 |
| 5 | 0.00590 ± 0.00028 | 0.00596 ± 0.00029 | 0.82 | 1.0105 ± 0.0015 |
| 10 | 0.00369 ± 0.00012 | 0.00370 ± 0.00013 | 0.51 | 1.0038 ± 0.0005 |
| 20 | 0.00231 ± 0.00006 | 0.00231 ± 0.00006 | 0.32 | 1.0016 ± 0.0003 |
| 40 | 0.00143 ± 0.00003 | 0.00143 ± 0.00003 | 0.20 | 1.0004 ± 0.0002 |

Base LSST+Euclid photometry:

| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.03850 ± 0.00039 | 0.11127 ± 0.00725 | 15.24 | 2.8901 ± 0.1599 |
| 5 | 0.00628 ± 0.00034 | 0.00635 ± 0.00035 | 0.87 | 1.0117 ± 0.0013 |
| 10 | 0.00381 ± 0.00014 | 0.00383 ± 0.00014 | 0.52 | 1.0044 ± 0.0006 |
| 20 | 0.00229 ± 0.00006 | 0.00229 ± 0.00006 | 0.31 | 1.0015 ± 0.0002 |
| 40 | 0.00152 ± 0.00003 | 0.00152 ± 0.00003 | 0.21 | 1.0007 ± 0.0002 |

## Frozen tables, observed information, mean over 8 noise seeds (beside)

seed61000, base glade:

| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.0407 | not defined | | not defined |
| 5 | 0.01148 | 0.01197 | 1.64 | 1.0429 |
| 10 | 0.00629 | 0.00636 | 0.87 | 1.0123 |
| 20 | 0.00372 | 0.00373 | 0.51 | 1.0043 |
| 40 | 0.00225 | 0.00225 | 0.31 | 1.0016 |

seed61000, base lsst:

| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.0405 | not defined | | not defined |
| 5 | 0.01147 | 0.01197 | 1.64 | 1.0429 |
| 10 | 0.00628 | 0.00636 | 0.87 | 1.0123 |
| 20 | 0.00372 | 0.00373 | 0.51 | 1.0043 |
| 40 | 0.00225 | 0.00225 | 0.31 | 1.0016 |

seed62000, base glade:

| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |
|---|---|---|---|---|
| 0 | 0.03966 | 0.21429 | 29.35 | 5.4027 |
| 5 | 0.00920 | 0.00944 | 1.29 | 1.0270 |
| 10 | 0.00525 | 0.00530 | 0.73 | 1.0086 |
| 20 | 0.00306 | 0.00307 | 0.42 | 1.0029 |
| 40 | 0.00192 | 0.00193 | 0.26 | 1.0011 |

The 20 golden events of seed61000 lie at z 0.016 to 0.067. Ranked from observed quantities only, 20 of 20 are the same (seed62000: 20 of 20).

## Grid check (registered; fiducial population, seed61000)

| h | Δ ln L, standard to doubled | Δ ln L, doubled to fourfold | golden events at the 1e-300 floor (1×/2×/4×) |
|---|---|---|---|
| 0.5 | 4.2e+02 | 3e+02 | 15/14/13 |
| 0.73 | -7.3e-08 | -4.8e-06 | 0/0/0 |
| 1.0 | 6.8e+02 | 2.9e+02 | 16/14/12 |

Not registered, never decides: the same comparison at the MAP's population, h = h_MAP + j Laplace s.d.

| j | h | standard to doubled | doubled to fourfold | at the floor (1×/2×/4×) |
|---|---|---|---|---|
| -60 | 0.502 | 4.4e+02 | 3.7e+02 | 15/14/12 |
| -40 | 0.577 | 2.3e+03 | -9.5e-07 | 5/0/0 |
| -20 | 0.652 | 5.3e-07 | -1.3e-06 | 0/0/0 |
| -10 | 0.689 | 1.2e-07 | -5e-07 | 0/0/0 |
| -5 | 0.708 | -7.6e-08 | 1.4e-06 | 0/0/0 |
| -3 | 0.715 | 4.6e-07 | 9.7e-07 | 0/0/0 |
| -1 | 0.723 | -2.1e-07 | -6.2e-06 | 0/0/0 |
| +0 | 0.726 | -5.3e-07 | 2e-08 | 0/0/0 |
| +1 | 0.730 | -2.5e-07 | -2.8e-06 | 0/0/0 |
| +3 | 0.738 | -1.6e-07 | -4.4e-06 | 0/0/0 |
| +5 | 0.745 | 1.2e-07 | 2.1e-06 | 0/0/0 |
| +10 | 0.764 | -5.7e-08 | 2.4e-09 | 0/0/0 |
| +20 | 0.801 | 1.8e-07 | -9.8e-07 | 0/0/0 |
| +40 | 0.876 | 5.5e+02 | 1.5e-06 | 1/0/0 |
| +60 | 0.950 | 1.9e+03 | 1.2e+03 | 14/9/3 |

## Joint fit, GLADE+ today + 20 golden hosts, doubled grid, exact C

| data | h_MAP | s.d. marg | s.d. cond | R_Lap | P | κ | s | starts |
|---|---|---|---|---|---|---|---|---|
| seed61000 | 0.7264 | 0.0037 | 0.0037 | 1.0047 | -0.97 | +1.13 | +0.77 | agree |
| seed61000, golden events alone | 0.7275 | 0.0037 | 0.0037 | 1.0000 | -0.66 | -1.48 | -0.05 | agree |
| seed62000 | 0.7304 | 0.0031 | 0.0031 | 1.0031 | +0.12 | +1.66 | +1.07 | disagree (h spread 5.0e-04), one or more at a prior bound |

Profile pull on seed61000: P_LR = -0.965 (converged: True). P and P_LR are measured from the truth 0.73, in Laplace marginal s.d. (C-21).

Band, 32 model-drawn sets: R_Lap 1.0011 to 1.0026 (2.5–97.5 %, median 1.0015); P -1.07 to +2.03 (median +0.35, mean +0.24, s.d. 0.86, extremes -1.22 and +2.22); h_MAP 0.7306 ± 0.0020; share with |P| > 3: 0.000; starts disagree in 0 sets, Powell not converged in 0.

Beside: h_MAP minus round 3's dark-only MAP (0.366) is +10.0 combined s.d.; minus M329's settled posterior (0.376 ± 0.042), +8.3.

Read without the grid rule, the other registered rules give: CALIBRATED ON THIS TABLE. This is not the registered word.
