FINISHED. M409 round 2: the repairs the fresh verifier asked for (`VERIFY-R1.md`).
READY

The word stands: the verifier found every number, hash, approval and test sound. Two statements in `REPORT-R1.md` were
wrong and are replaced here: that the first page carries the misfit and the 1.000 (printed, it did not), and that the
card was right to call the note "two pages".

## One line of proof per finding

| finding | repair | proof |
|---|---|---|
| F1 the misfit prints on page 2 | It is now the first paragraph under "The answer", with both numbers | Page 1 of the print, quoted below, on Letter and on A4 |
| F1b other first-page claims print on page 2 | A print style in `build.py`; the figure and the lesser doubts moved behind the first-page claims | 26 texts, covering every claim the registration marks "P", looked for on page 1: none missing on Letter, none on A4 |
| F2 the named commit has no check | "branch `main`, which holds the note and its check. The result files are as of commit `c8d70d9f`" | Clone of `main` with this branch merged: the command exits 0 (below). True on GitHub only once the note has landed |
| F3 the card's length and place | Summary: "prints on seven pages: under three of text, then a table"; the misfit on page one, "first under 'The answer'" | `pdfinfo`: 7 pages on both papers, the appendix starts on page 3; first chip of both questions "Not yet"; `preflight-r2.txt` |

Also repaired: in the print the long equations were cut off at the right edge; they now wrap or fit. And `preflight-r1.txt` held
question texts of other cards; those lines are gone from the file and `preflight-r2.txt` leaves them out. They stay in this
branch's history (`a9601e83`), which a landing makes public, as earlier rounds did.

Moved, not rewritten: no number, claim, approval or literal changed; `claims.json` is the same file as in round 1. The text
has 1,799 words before the appendix.

## Page 1, as printed

Headless Chromium, default settings. Letter by `--print-to-pdf`; A4 by the same print call with only the paper size set.

```
letter missing from page 1: none (26 looked for)
a4 missing from page 1: none (26 looked for)
```

Page 1 on A4:

```
What can extreme mass-ratio inspirals teach us, and how much of it is really about the
Hubble constant?
The author approved the methods; no outside reader has checked them yet. From the README: “This code is AI-assisted and human-
verified. The author owns all scientific decisions”.

What we asked
LISA will see small compact objects spiralling into massive black holes. Such a signal gives a distance and a redshifted mass, but no
redshift. That must come from a galaxy catalogue that may hold the host, or from what we assume about the population of sources. So
what do these events teach us? The Hubble constant, H₀ = 100 h km/s/Mpc, is one output, and it is tied to the others. The reference
forecasts assume catalogues that may not hold the typical host (for example Laghi et al. 2021); we quantify what remains.
Our question: how much of the information on h is an assumption about the population? Inside one simple model, we compare the
error on h with the population held fixed and with it free. A large ratio means the small error was bought by assuming the population.

The answer
First, a warning. Fitted to the simulated events themselves, with the population free, this model gives h = 0.376 ± 0.042 (posterior).
The simulation was made with 0.73. So the model does not describe these events well, we do not know why, and this is a caution on
every number here, including the factor below.
Inside this model, freeing the population widens the error on h by a factor 3.18, with a Monte Carlo error of about 0.28, for our
reading of today's GLADE+ galaxy catalogue. This is the model's expected Fisher estimate, the mean over 16 model-drawn sets of
1590 events, as many as our first simulated table holds. (Its error is scaled back from a larger run; the result file prints one that is too
small.) A second table gives 3.23. With 128 sets the two tables give 3.08 ± 0.10 and 3.05 ± 0.15.
In the Fisher matrix this shows as a near-degeneracy: h and the evolution of the event rate with redshift are correlated at −0.992. The
events fix one combination of the two; the prior on the rate does the rest.
 catalogue                                       error on h,           error on h,           factor share of the fixed-population information
                                                 population fixed      population free              that needs no host
 GLADE+ today                                    0.0389                0.1239                3.18    0.999
 LSST+Euclid photometry                          0.0388                0.1192                3.08    0.989
 pointed spectroscopy of twenty hosts, assumed   0.0022                0.0022                1.001   0.003
 identified (“undefined”)

On GLADE+ twenty such hosts give an expected error of 0.0023 and a factor of 1.002. The calibration word, also for the last row, is
“undefined”: the numerical check of the likelihood failed, on a finer grid as well.
        The factor depends on the prior on the rate evolution. For prior widths of 0.125, 0.25, 0.5, 1 and 2 it is 1.31, 1.90, 3.18, 5.08
        and 6.68. We fixed 0.5 beforehand. It is a choice, so read the result as a curve. It crosses 1.30 at a width of 0.122 (0.121 on the
        second table). That line is one reviewer's judgement, not a law.
        It depends on the number of events. Scaled to 139 events, a published four-year count (Pozzoli et al. 2023), the factor is 1.40.
        It depends on how distance errors grow with distance. In our draws a more distant source has a larger error. With the error of
        a randomly chosen event instead, the factor falls from 3.08 to 1.000. We do not know why, and no file holds the two errors
        behind that ratio. The answer rests on this scaling.

Why to doubt it
The misfit.
        On 32 tables drawn from the model itself, the best fits scatter as 0.730 ± 0.061. This scatter is not a posterior width: it is
        narrower than the forecast error, as expected when the truth sits at the centre of the priors.
        With the population held at its assumed values, the simulated table gives 0.719 ± 0.038. This is partly circular: those values
        were fitted to the same table with h set to the truth.
        The largest gap between cumulative distributions of table and model is 0.309 in source mass, 0.083 in redshift and 0.134 in
        loudness at a given mass. The most extreme model-drawn sets reach 0.037, 0.040 and 0.037.
Two estimates of the same matrix disagree. The factor uses the outer product of the scores; the curvature should agree within a
fraction of 0.10. With 16 sets it gave 2.79, a gap of 12.4 %: the check failed. With 128 sets the gap was 7.8 ± 3.2 % (10.8 ± 3.5 % on
the second table), and the outcome was “unsettled”.
```

On page 2: the figure, the rest of the doubts, the limits and the model.

## The command, on `main` as it would be after landing

```
$ git cat-file -e c8d70d9f:paper/rank1_note/build.py
fatal: path 'paper/rank1_note/build.py' exists on disk, but not in 'c8d70d9f'
exit 128 (the old text's commit)
a fresh clone, branch main, this branch merged as a landing would
$ python paper/rank1_note/build.py --check
the note agrees with its result files
exit 0
$ python -m pytest darksiren_emri_test/rank1_note darksiren_emri_test/rank1 --collect-only
========================= 100 tests collected in 1.40s =========================
```

## Checks

| check | result |
|---|---|
| `build.py --check` | exit 0 |
| new tests with `INVOCATION_ID=x JOURNAL_STREAM=x` | 25 passed |
| ruff check, ruff format --check, mypy as in `ci.yml` | exit 0 each |
| `git rev-parse HEAD:darksiren_emri` | `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, unchanged |
| `main` | not moved since `c8d70d9f`; nothing to merge |

The fast suite was not run again: only the note's own files changed.

## What to know

- No test guards the printed page: GitHub's check has no browser step here. A longer first page could push claims to page 2
  again. About a tenth of page 1 is free.
- With other fonts than the ones on this host the page can break a little differently.
- The test that hangs now and then (`test_venue_transfer.py`) can still refuse the Land tap.

## Budget

Wed Dec 23 01:24:40 AM CET 2026 | R2 repairs done | meter 2.965 M, wall 274 min (read by the meter at 2026-12-23T01:23:36+01:00). Stop line for this round: 3.7 M.
