# Why the fit without hosts misses — read-out (misfit diagnosis, round 1, M344)

**Registered word: POPULATION LAW IN PART; the rest: THE DRAW — on both tables.**

**Do not read that word as the cause.** The round tested the law `Model1CrossCheck.emri_distribution`. The frozen
tables were not drawn from it: `data_simulation` drew their hosts with `draw_mixture_hosts`
(registration § 2.2, found and written down before any number). The commit that made them, `03cfe80`, is the one
recorded in `cluster/datasets.yaml`, which rests on the run metadata alone. Neither half of the word says what its name suggests:

- **"Population law in part"**: the whole law moves h from 0.366 past the truth to 1.23, the end of the allowed
  range. The rule counts that as "part" because it asks how far h moved (f = 2.4), not whether it stopped at 0.73.
- **"The draw"**: the draw test fired on one of two marginals, by a hair (log M: 0.0336 against the largest of 32
  references, 0.0323; z: not). By chance alone, one of two marginals would do this about 6 % of the time. The
  sampler it tested did not make these tables.

**What the other evidence points to: the detection model.** It is a candidate, not the registered finding; see
"Beside, not registered".

Every number is provisional until the owner approves D6, and mock-internal. Population-only information channel, noise
seed 192000. P and P_LR are measured from the truth 0.73, P in Laplace marginal s.d. of the same fit (C-21).

![Where each fit lands, and how far the table is from the model](misfit_figure.png)

## Control and reproduction (both hold)

- Dark MAP on seed61000: h 0.3658 ± 0.0358, κ −1.102, s +0.819; P −10.2, P_LR −5.2. Round 3 gave 0.3658.
- At that MAP ln L moves by 2e-7 nat on the doubled per-event grid and by 5e-5 on the doubled α grid (limit 0.1). The
  two distance relations agree to 2.2e-7 (limit 1e-4). The table matches 50 direct calls to 3.7e-8 (limit 1e-6).

## The three variants

h is at the upper prior bound, 1.23, in every variant fit, so its s.d. and P are formal values at an edge.

| table | law | h | s.d. | P | P_LR | f | nuisance | ln post at the fit / at h = 0.73 | reading |
|---|---|---|---|---|---|---|---|---|---|
| seed61000 | dark model (reproduction) | 0.3658 | 0.0358 | −10.2 | −5.2 | 0 | κ −1.10, s +0.82 | −4965.8 / −4979.4 | |
| seed61000 | B1 whole law | 1.23 (bound) | 0.035 | +14.2 | +22.3 | 2.37 | | −5127.9 / −5377.1 | PART |
| seed61000 | B2 mass law only | 1.23 (bound) | 0.248 | +2.0 | +11.3 | 2.37 | κ +1.04 | −5226.0 / −5289.6 | REMOVES |
| seed61000 | B3 redshift law only | 1.23 (bound) | 0.036 | +13.7 | +14.2 | 2.37 | s +0.71 | −4894.3 / −4995.4 | PART |
| seed62000 | dark model (reproduction) | 0.3169 | 0.0329 | −12.6 | −6.5 | 0 | κ −1.18, s +1.07 (bound) | −4941.8 / −4963.0 | |
| seed62000 | B1 whole law | 1.23 (bound) | 0.034 | +14.9 | +24.2 | 2.21 | | −5341.0 / −5633.7 | PART |
| seed62000 | B2 mass law only | 1.23 (bound) | 0.132 | +3.8 | +14.4 | 2.21 | κ +1.08 | −5492.6 / −5596.8 | PART |
| seed62000 | B3 redshift law only | 1.23 (bound) | 0.035 | +14.1 | +12.4 | 2.21 | s +1.02 | −4883.3 / −4959.7 | PART |

- B2's "REMOVES" on seed61000 is the letter of the rule: at the edge its s.d. is 0.25, so |P| is under 3. Its P_LR is
  +11. It does not enter the word, which looks at B2 and B3 only when B1 REMOVES.
- The three starts agree in every variant fit. On seed62000's dark model they do not (h 0.311, 0.317, 0.317), and
  round 3's FULL fit gave 0.290 there.

Self-checks, 8 sets drawn from each variant's own law, with seed61000's calibration and number of events (all starts
converge). They also stand for seed62000's readings:

| variant | mean h | s.d. | offset from 0.73 | tolerance | holds |
|---|---|---|---|---|---|
| B1 | 0.7288 | 0.0183 | −0.0012 | 0.0194 | yes |
| B2 | 0.7562 | 0.0595 | +0.0262 | 0.0631 | yes |
| B3 | 0.7460 | 0.0158 | +0.0160 | 0.0167 | yes, narrowly |

## Predictive checks: the landed model at the fiducial, KS distance

| check | seed61000 | seed62000 | largest of 32 model-drawn sets, seed61000 / seed62000 | outside all 32 |
|---|---|---|---|---|
| A1 redshift | 0.083 | 0.100 | 0.040 / 0.041 | both tables |
| A2 source mass | 0.309 | 0.463 | 0.037 / 0.036 | both tables |
| A3 detection, loudness at given mass | 0.134 | 0.100 | 0.037 / 0.034 | both tables |

A3's formula does not use the population law, but the fitted horizon does, through its weights. With the horizon refitted
under the drawing law (row T below), the adversarial reader found 0.104 and 0.058, still above the sets. Its ten equal bins hold 168, 217, 180, 201, 173, 198, 177, 111, 83 and 82
events (159 expected in each): the simulation has fewer very loud events than the fitted lognormal horizon allows.
For seed62000 the 32 sets are redrawn with that table's own calibration.

## The draw test (H4)

64 samplers, 1,600 draws: KS 0.0336 in log M (32 references: largest 0.0323) and 0.0243 in z (largest 0.0471). Any effect is
about ten times smaller than the mass mismatch of A2. The test does not depend on the table, so "on both tables" does
not repeat it.

## Beside, registered, never deciding: B1 with the detection probability refitted under the whole law

h = 1.23 (bound) on both tables; P_LR +19.3 and +20.9.

## Beside, not registered, deciding nothing: the law the tables were drawn from

`draw_mixture_hosts` draws dark hosts (95 % of events) from the Rank-1 φ at s = −0.43, with rate exponent κ₀ + κ = 0 and
z < 1.5. Row T puts that law in the likelihood, with the factor (1 − f_k(z)) neglected, and fits h.

| row | seed61000: h, P_LR | seed62000: h, P_LR |
|---|---|---|
| T, landed detection | 1.23 (bound), +15.1 | 1.23 (bound), +16.2 |
| T, detection refitted under T | 1.23 (bound), +13.4 | 1.23 (bound), +14.0 |
| T, dark hosts only, landed detection | 1.23 (bound), +12.1 | 1.23 (bound), +12.9 |

Putting in the tables' own law, without its (1 − f_k) factor, does not repair the fit. The detection model is the leading
candidate for what is left; it is not isolated. The dark hosts against that law times the landed P_det, at h = 0.73
(10 %, 50 %, 90 % quantiles):

| | log₁₀ source mass, table | predicted | z, table | predicted | KS mass / z |
|---|---|---|---|---|---|
| seed61000 | 5.38, 5.58, 5.79 | 5.22, 5.44, 5.73 | 0.28, 0.50, 0.74 | 0.23, 0.52, 0.93 | 0.33 / 0.13 |
| seed62000 | 5.38, 5.58, 5.79 | 5.08, 5.34, 5.68 | 0.29, 0.51, 0.74 | 0.23, 0.52, 0.95 | 0.48 / 0.15 |

Refitting the detection under T does not cure the mass mismatch (KS 0.34 and 0.50, from the adversarial reader).

The fitted detection lets in too many light and too many distant sources. A free mass slope can absorb the first (s
moves to +0.82) and a free κ the second, and h moves with them. That is a reading, not a tested chain.

## Predictions against results

| row | predicted | result |
|---|---|---|
| Reproduction, C0 | hold | held |
| B1 | PART or NONE, \|P\| > 3 | PART, as predicted |
| B2, B3 | neither REMOVES | **missed** for B2 on seed61000 (at the bound, P +2.0) |
| Self-checks | all hold | held, B3 narrowly |
| A1, A2, A3 | moderate; far outside; outside | as predicted |
| H4 | no marginal outside the 32 references | **missed**: log M, by 4 % |
| Word | DETECTION MODEL, with or without the prefix | **missed**: the prefix came, then THE DRAW |
| seed62000 | same word | same word |

## What this round cannot show

- The cause, as a registered finding: the four hypotheses were written for a law that did not make these tables.
- Whether a repaired detection model brings h back to 0.73. Nothing was repaired here.
- What the simulation's detection probability is: the injection pool is on the cluster (C-25).
- The size of the neglected (1 − f_k) factor, or of the 5 % catalogue hosts beyond the dark-only row.
- Anything about real data, or a new calibration word for M342.

**What would separate:** the same likelihood with the production detection probability from the injection pool, under the
drawing law of `draw_mixture_hosts`, with a rule that asks whether h lands at 0.73 and not only how far it moves.
