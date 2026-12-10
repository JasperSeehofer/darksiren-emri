# Rank 1, round 3 — the joint likelihood (the Rank-1 model's own), readout (mission M320)

**Word: UNDEFINED (provisional).** chain not converged in its limit. Flags: non-Gaussian.

**Headline:** R_post on the seed61000 table (GLADE+ today, FULL information channel, σ_κ = 0.5, noise seed 192000) = **1.091 ± 0.029** (± = Monte Carlo error, batch means); model band (2.5–97.5 % of R_Lap over 32 model-drawn sets) **2.541 – 4.463**, median 3.031. Item 1 outcome letter: **P**.

Beside it, never deciding: round 2's approved R_GLADE 3.182 (Monte Carlo error about 0.28, K = 16); R_OPG 3.08 and R_H 2.838 (A2, K = 128). Every number here is provisional until the owner approves addendum D3 (C-10). The A1 verdict is not re-read (C-32).

Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md`.

## Headline table (seed61000)

| quantity | value |
|---|---|
| R_post | 1.091 ± 0.029 |
| R_Lap(table) | 2.156 (smallest eig(H+P) 4.718) |
| posterior s.d. of h (nuisances free) | 0.0419 |
| conditional s.d. of h (nuisances at fiducials) | 0.0384 (first-grid edge mass 1.19e-25) |
| 68 % half-width | 0.0423 |
| posterior mean of h; pull (mean − 0.73)/s.d. (reference: posterior s.d., C-21) | 0.3770; -8.43 |
| 99 % interval of h | [0.287, 0.499] (support [0.23, 1.23]) |
| MAP θ (h, κ, s, a, σ_rel) | 0.3659, -1.1012, 0.8193, 7.4833, 0.5390; multimodal False |
| chain | converged False, 1000 steps × 16 walkers, τ_max 43.8, burn-in 88, acceptance 0.54, 131 min, init laplace |
| share of chain samples with an event at f_cat > 0.01 outside its catalogue window | 0.0 |

## κ curve (C-33; reweighted from the σ_κ = 0.5 chain)

| σ_κ | R_post | ESS | resolved |
|---|---|---|---|
| 0.125 | 0.651 | 14 | not resolved |
| 0.25 | 0.849 | 54 | not resolved |
| 0.5 | 1.091 | 333 | not resolved |

σ_κ* (R = 1.30): not crossed in the resolved range. Widths 1.0 and 2.0 need their own run: next round.

## Model band (64 or 32 model-drawn sets, A1's recipe, seed61000 calibration)

- sets: 32; R_Lap = +∞: 0; flagged multimodal: 5; sets 1–16 bit-identical to A1: True
- band 2.541 – 4.463 (bootstrap 95 % interval of p2.5 [2.258, 2.841], of p97.5 [3.646, 5.045]; never decides)
- median 3.031 against R_H 2.838 and R_OPG 3.08 (round 2, K = 128)
- coverage of h = 0.73 by the Laplace 68 % interval: 0.97 (against 0.68; over-coverage expected: the priors centre on the model's truth)
- pulls (h_MAP − 0.73)/Laplace s.d. (reference: Laplace marginal s.d., C-21): mean -0.05, s.d. 0.51

## Grid check and probe

- probe: 0.105 s per evaluation (threshold 0.12 s), peak RSS 174 MB
- field bit-identical to `budget.build_comb` on round 1's grid: True
- interpolated C against the exact sums: ok False; doubled nodes and width: ok True; score against A1's grid: ok True
  - h = 0.5: max |Δ ln C| 2.2e-03; Δ ln L interp−exact +4.10e-07; doubled−standard -0.000 nat
  - h = 0.73: max |Δ ln C| 2.2e-03; Δ ln L interp−exact +2.59e-07; doubled−standard -0.000 nat
  - h = 1.0: max |Δ ln C| 2.2e-03; Δ ln L interp−exact +8.44e-08; doubled−standard +0.000 nat
  - score (h, κ, s, a, σ_rel) A1 grid / data grid / tolerance: -8.886 / -8.889 / 0.257; -3.587 / -3.587 / 0.069; 435.813 / 435.813 / 0.194; 0.109 / 0.109 / 0.020; -0.232 / -0.232 / 0.050

## Consistency rows

- R_Lap(table) 2.156 against the band 2.541 – 4.463 (like for like): outside
- seed62000 table: R_Lap 2.283; round 2's R_GLADE 3.229
- R_Lap on the seed61000 table over noise seeds [192000, 192001, 192002, 192003, 192004, 192005, 192006, 192007]: 2.156, 2.211, 2.331, 2.209, 2.239, 2.033, 2.293, 2.252
- R_Lap, population-only information channel (seed61000, noise 192000): 2.147

## Additions (executor, from the run files; never decisive)

- **Exact C.** The interpolation check failed its registered threshold, so every item-2 number
  above uses the exact sums (A3 §6). The exact-C probe took **0.413 s** per evaluation; by the probe
  rule the band is 32 sets and the seed62000 chain is cut (`joint/probe_exactC/`). The 0.105 s line
  above is the interpolated probe.
- **The chain** stopped at 1,000 steps (131 min). Convergence needs 30 τ_max ≈ 1,310 steps and a
  τ change under 5 % (last change 11.7 %). Hence the word UNDEFINED; R_post and the κ curve are
  reported from the unconverged chain.
- **Where the fits sit (MAP), table against the model's own tables.**

| | h | κ | s | a | σ_rel |
|---|---|---|---|---|---|
| seed61000 table, MAP | 0.366 | −1.10 | +0.82 | 7.48 | 0.54 |
| 32 model-drawn sets, MAP mean ± s.d. | 0.730 ± 0.061 | | −0.42 ± 0.05 | | |
| fiducial (prior centre) | 0.73 | 0 | −0.43 | 7.45 | 0.55 |

  The table's MAP h lies about 6 band s.d. from the band mean, and its s about 27. At the fiducial,
  the table's total score in s is 435.8, about 20 √F_ss of round 2's expected Fisher. Over the noise
  seeds 192000–192007, h_MAP is 0.365–0.367: the pull comes from the table, not from one noise draw.
  The seed62000 table gives MAP h 0.29. Reading: the frozen tables do not look like draws from the
  Rank-1 model. This is round 1's misfit, now in the joint fit. **It is a candidate, not a
  finding**, because the word is UNDEFINED (the contract names the misfit only under DIFFERS with
  R_Lap(table) outside on the same side; R_Lap(table) is outside below).
- Population-only R_Lap 2.147 ≈ FULL 2.156: the catalogue terms carry almost nothing at GLADE+
  depth, as in round 2.
