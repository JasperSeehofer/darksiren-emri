# Outside read of paper/rank1_note/NOTE.md

I read the note alone first and wrote down my doubts, then opened six files: `expected_fisher.json`, `EXPECTED_FISHER_READOUT.md`, `GAP_CAUSE.md`,
`GAP_CAUSE.json`, `MISFIT_READOUT.md`, `A4_READOUT.json`.

**Result: no fatal finding, 11 serious, 9 small.** Every number I checked agrees with its file. The trouble is in what the note leaves out and in a
few explanations that the files do not support.

"My arithmetic" marks numbers that I computed from the stored matrix `F_exp` (first table, GLADE+ today) and the four prior widths. No file holds
them, so they must not enter the note without a source.

## Serious
**O1. The note never says why the factor is about 3, and the reason changes how one reads it.**
Sentence: "freeing the population widens the error on h by a factor 3.18". The read-out gives a correlation of −0.992 between h and the rate evolution
κ. The events measure one combination of the two; the assumed prior on κ does the rest. My arithmetic: the data narrow κ only from 0.5 to 0.46, and κ
alone gives 3.18 while the mass slope alone gives 1.03. So 0.124 is close to the chosen prior width times the slope of the degeneracy. The note shows
the dependence on the width but not that the answer is essentially that choice.
Fix: give the correlation in "The answer" and say in one sentence that the prior on κ sets the free error.

**O2. The input that decides the answer has no support.**
Sentence: "rate evolution κ | 0, about a fitted κ₀ | 0.5 | uncertain at order one". If it is uncertain at order one, the width should be 1, and the
factor is 5.08. The two galaxy-relation priors and the slope prior have a reference; this one, which matters most, has none.
Fix: give a source for 0.5, or present the result as a curve with 3.18 as one point on it.

**O3. The model's rate law is known to differ from the law that made the simulation, and the note does not say so.**
Sentences: "we do not know why"; "The centre κ₀ (-1.45 …) … fitted to the simulated table at the true h". `MISFIT_READOUT.md` says that 95 % of the
events were drawn with κ₀ + κ = 0 and z < 1.5. The model is centred at −1.45, about three prior widths away, and integrates to z = 3.0. The Fisher
read-out also calls κ₀ "not reconciled" with the simulation's own rate. A reader would want this before any fit. It is not the whole cause, since
putting the law in drives h to 1.23, but it is a known mismatch.
Fix: state the drawing law beside κ₀, and say that a fitted κ₀ may be absorbing an error in the detection model.

**O4. The explanation of the second table's two values is not what the file says.**
Sentence: "gave 0.290 in one round and 0.317 in a later one, because its starting points do not agree". The three starts of the later fit gave 0.311,
0.317 and 0.317. That spread does not reach 0.290. The two rounds also used different likelihoods: 0.290 is from the full one, 0.317 from the
population-only one. In the later fit the mass slope sat at its bound (+1.07), which the note does not mention.
Fix: remove "because", name the two likelihoods and the bound.

**O5. By the note's own definition, the full fit gives 1.10, not 2.48.**
Sentence: "The full fit of the first table gives 2.48 ± 0.06". The note defines the factor as free error over fixed error. It quotes 0.042 (free) and
0.038 (fixed) for this table, and their ratio is 1.10, below the 1.30 line. The 2.48 divides instead by 0.017, the fixed error at the wrong best fit
(`/F_A4/sigma_A4`). The note says that the definition changed after the result was seen, which is honest, but not what the new definition is. The
reader cannot see why 1.10 should be set aside.
Fix: give both definitions in one line each, the value 0.017, and the reason for preferring the second.

**O6. Two different kinds of error bar are shown as one.**
Sentence: "the same kind of fit returns 0.730 ± 0.061"; also the right panel of the figure. 0.061 is the scatter of best fits over 32 tables. 0.042
and 0.038 are widths of a posterior. The first page forecasts 0.124 for the same free case, so a reader will ask why the scatter is half of that.
There is a good answer: the truth sits at the centre of the priors in every drawn table, so the scatter leaves out the prior's share. My arithmetic
gives 0.061 for that scatter, in agreement. The note does not say it.
Fix: label the bars by kind, and explain 0.061 against 0.124.

**O7. The mean-score failure is under-reported.**
Sentence: "failed with 128 (rate evolution at −3.19 standard errors)". On the second table the same check gives +4.45 for h itself and −4.79 for κ
(`GAP_CAUSE.md`). A score for h that is not zero means a biased h, which is the note's subject. The note gives only the milder failure and names only
κ.
Fix: add the second table's two values.

**O8. The likelihood is not the one that the model-drawn sets come from, and this is hidden among the assumptions.**
Sentence: "The distance error carries no information of its own, although our draws tie it to the distance." If the error depends on the true
distance, its density belongs in the likelihood. Leaving it out breaks both checks in principle: the mean score need not be zero, and the two
estimates need not agree. Then neither estimate is strictly the Fisher matrix. The files show that the mean score passes and the gap vanishes when the
tie is cut, though the registered test reads "unresolved".
Fix: say this under "Two estimates of the same matrix disagree", as the leading suspect and not as a finding.

**O9. The result that the factor falls to 1.000 cannot be interpreted as written.**
Sentence: "When we cut that tie, the factor falls from 3.08 to 1.000." The note does not say how the tie was cut. The file does: each error was drawn
from a randomly chosen row of the table. This gives some distant events very small errors, so the set of events is a different one. The note also does
not say whether the fixed error shrank or the free one did. `GAP_CAUSE.json` holds only the ratios. This is the strongest objection to the headline
and it gets five short sentences.
Fix: describe the replacement, and give both errors on h if a file holds them. If none does, say so.

**O10. The matter density is held fixed and the note never says so.**
Sentence: "The factor barely moves"; "the population hardly matters"; the table of free parameters. For GLADE+ it is harmless (3.18 becomes 3.19). For
pointed spectroscopy, freeing it takes the error from 0.0022 to 0.0026 and the factor from 1.001 to 1.17 (`/robustness_seed61000`, `Om_free`). The row
that looks most robust is the one that depends on it.
Fix: state the fixed cosmology in the model section and give the 1.17.

**O11. "GLADE+ today" and the simulation do not have the same share of catalogued hosts.**
Sentence: "In that reading 0.02 % of the hosts are catalogued." That is 0.4 events per set. The simulation the note fits drew about 5 % of its hosts
from the catalogue (`MISFIT_READOUT.md`), some 250 times more. The 0.999 in the first table rests on the 0.02 %.
Fix: give both shares and say which one each result uses.

## Small
**O12.** "a Monte Carlo error of about 0.28". The result file and its read-out give 0.025. The 0.28 is scaled back from the 128-set run because the
first estimate was too small. Fix: say so, or a reader who opens the file finds a factor of 11.

**O13.** "A second simulated table gives 3.23. With 128 sets the first table gives 3.08 ± 0.10." The second table with 128 sets gives 3.045 ± 0.151.
Fix: add it, and lead with the 128-set values, which are the better ones.

**O14.** The factor at the other prior widths has no error, in the text or in the figure. The stored error grows from 0.003 to 0.28 along the curve
and is itself too small (O12). Fix: say that the wide end is poorly known.

**O15.** "1590 events" and "Scaled to 139 events". No observing time, and no reason for 139. The factor is 3.18 or 1.40 depending on this. Fix: say
what each number stands for.

**O16.** "h = 0.376 ± 0.042" and then "Its h stays between 0.365 and 0.367". The first is a posterior mean, the second a best fit. Read together they
look inconsistent. Fix: name them.

**O17.** The model box does not define Φ, μ or σ_hor, and writes f as a constant. The text gives f a dependence on black-hole mass, and the catalogue
section gives it one on distance. Fix: write the arguments and add one line of definitions.

**O18.** "How much of the information on h is an assumption about the population?" is asked but answered with a ratio of errors. Fix: explain how the
ratio answers it. In terms of information, 3.18 means that about 90 % is lost (my arithmetic, 1 − 1/3.18²).

**O19.** "The reference forecasts assume catalogues that may not hold the typical host" names no forecast. Fix: cite them or drop the sentence.

**O20.** "0.134 in the detection check" is not explained. Fix: say that it compares loudness at a given mass. The appendix label "loud" does not help
either.

## Numbers I checked
Each was read from the JSON file with my own Python command, except the last three, which I read in the `.md` file.

| number in the note | place | value in the file | agrees |
|---|---|---|---|
| 3.18 | `/verdict/R_seed61000` | 3.18245 | yes |
| 3.23 | `/verdict/R_seed62000` | 3.22911 | yes |
| 0.0389, 0.1239 | `GLADE+ today/FULL` | 0.038947, 0.123947; ratio 3.182 | yes |
| 0.0388, 0.1192, 3.08 | `LSST+Euclid photometry/FULL` | 0.038751, 0.119245, 3.0772 | yes |
| 0.0022, 0.0022, 1.001 | `pointed spectroscopy (N=20)/FULL` | 0.002175, 0.002179, 1.00149 | yes |
| 0.999, 0.989, 0.003 | `pop_share_cond_info` | 0.99939, 0.98938, 0.00312 | yes |
| 1.31, 1.90, 3.18, 5.08, 6.68 | `/kappa_curve/seed61000/points` | 1.313, 1.904, 3.182, 5.078, 6.675 | yes |
| 0.122, 0.121 | `sigma_kappa_star` | 0.12175, 0.12099 | yes |
| 1.40 | `N139_scaled/R` | 1.40368 | yes |
| 3.08 to 1.000 | `GAP_CAUSE.json` `/A2/R_OPG`, `/T1/R_OPG` | 3.0803, 1.0003 | yes |
| 0.376 ± 0.042 | `A4_READOUT.json` `/posterior` | 0.37587, 0.04211 | yes |
| 2.48 ± 0.06; 2.54 to 4.46; 1.10; 2.16 | `A4_READOUT.json` | 2.4832, 0.0571; 2.5412, 4.4630; 1.0971; 2.1562 | yes |
| 0.309, 0.083, 0.134 and 0.037, 0.040, 0.037 | `MISFIT_READOUT.md` | the same | yes |
| 12.4 %, 7.8 ± 3.2 %, 10.8 ± 3.5 % | `EXPECTED_FISHER_READOUT.md` | the same after rounding | yes |
| 1.23 | `MISFIT_READOUT.md`, row T | 1.23 (bound) | yes |

I also rebuilt both errors and the factor for all three catalogues and both tables from the stored `F_exp` and the priors in the note. They agree with
the stored values, so the formula in the note is the one that was used.

## What I find convincing
- The doubts come early and are blunt. The misfit is announced before the headline number.
- The calculation is consistent: matrix, priors, errors and factor fit together, and the 0.061 scatter of the 32 model-drawn fits is what the stored
matrix predicts. Inside its own model, the fit works.
- That h and the rate evolution are nearly degenerate without hosts is believable and shows on both tables.
- Twenty events with certain hosts remove the dependence on the population, within the model. The direction is safe.
- The failed checks, the unregistered test and the definition fixed after the fact are all admitted.

## What I could not check
- Whether peculiar velocities are in the error for the twenty nearby hosts. At redshift 0.016 they are a few percent of the recession velocity, and
the note does not mention them. It should.
- Whether twenty certain identifications are realistic. The median event has about 22,000 candidates in that catalogue.
- The errors on h with the tie cut (O9), and anything that needs a new fit or the simulation's own detection probability.
- The golden-host numbers, 0.719 ± 0.038, the 0.365 to 0.367 range, the approvals and the quoted papers: I did not open those files, and I had no
network. I did not run `build.py --check` or the tests.
