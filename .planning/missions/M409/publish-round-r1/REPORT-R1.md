FINISHED. M409 round 1: a note on the Rank-1 result that an outside physicist can check.
READY

The note is `paper/rank1_note/NOTE.md` (1,796 words before the appendix; `NOTE.html` is the same text on one page). It has 103
claims, each with its file, that file's sha256 and one of the owner's five approvals. The first page says that the model,
fitted to the simulated events, gives h = 0.376 ± 0.042 where the simulation was made with 0.73. No new number was
computed, no frozen or landed file changed, and nothing was sent.

**Why READY:** no derivation step behind a first-page claim fails, no claim fails at its place, neither reader graded a
finding fatal, and all 33 findings have an answer. Nobody outside has read the note yet.

## Budget

Asked 3.05 M, cap 4.1 M. Readings (the meter lags by up to a minute):

- Tue Dec 22 08:50:46 PM CET 2026 | item 0 done | meter 0.063 M, wall 0 min (read by the meter at 2026-12-22T20:50:24+01:00)
- Tue Dec 22 08:58:00 PM CET 2026 | registration written by the judge | meter 0.511 M, wall 7 min (read by the meter at 2026-12-22T20:57:25+01:00)
- Tue Dec 22 09:01:33 PM CET 2026 | items 2 and 3 done | meter 0.806 M, wall 11 min (read by the meter at 2026-12-22T21:01:26+01:00)
- Tue Dec 22 09:06:10 PM CET 2026 | outsider's read answered | meter 1.14 M, wall 15 min (read by the meter at 2026-12-22T21:05:27+01:00)
- Tue Dec 22 09:13:38 PM CET 2026 | both attacks answered, faults planted | meter 1.589 M, wall 23 min (read by the meter at 2026-12-22T21:13:29+01:00)
- Tue Dec 22 09:44:17 PM CET 2026 | suite green; report | meter 1.833 M, wall 54 min (read by the meter at 2026-12-22T21:43:36+01:00)
- Tue Dec 22 10:05:37 PM CET 2026 | report written | meter 1.93 M, wall 75 min (read by the meter at 2026-12-22T22:04:42+01:00)

The two judge calls and the outsider's read were the largest single costs.

## Items

| item | commit | state |
|---|---|---|
| 0 start checks | `ba5acfb9` | all hold: base, clean tree, freeze hash, five approvals, six file hashes |
| R registration by the Fable judge | `910786d9` | committed before the claims file and the text |
| 1 build and tests, red first | `33524230` | 25 tests; all red on the stub, T10 green once the note existed |
| 2 claims file | `8586256a` | values read from the files by script, none copied by hand |
| 3 text and figure | `ca7eae40` | |
| 4a the outsider's read and repairs | `9a7d5021` | no fatal, 11 serious, 9 small |
| 4b the judge's adversarial read and repairs | `8f711a78` | no fatal, 4 serious, 9 small |
| 5 planted faults | `8f711a78` | all three refused |
| N thread entry, merge, checks, card | `838c0859` and this commit | `main` had not moved: "Already up to date" |

Nothing on the cut list was cut.

## Tests

| run | result |
|---|---|
| new tests on the stub (`red-first.txt`) | 25 failed |
| new tests on `build.py`, with `INVOCATION_ID=x JOURNAL_STREAM=x` | 25 passed |
| fast suite, once, on the merged tree | 2125 passed, 31 skipped, 30 deselected, exit 0, 15 min 51 s |
| ruff check, ruff format --check, mypy as in `ci.yml`; ruff on `build.py` | all exit 0 |

**One hand on the suite run.** At 97 % it stopped in `validation/test_venue_transfer.py`, the test known to hang now and
then: a forked child had used no CPU for about four minutes. I stopped that one child, a process of my own run, and the
suite went on to the end with no failure. Its "exit 0" therefore had help in that file. I asked for a second turn to run that file unaided and was refused for 25 minutes (host load, then another mission's landing), so that repeat was **not done**.
The landing runs the same suite with a 20-minute limit, so this hang can refuse the Land tap.

| proof | red on the stub |
|---|---|
| T1 printed value differs, T2 one byte changed, T3 not approved, T4 ledger line or cover, T5 undeclared digit, T6 unknown or unused id, T7 misfit after the discussion | yes: the stub built the note anyway |
| T8 hand-edited output, T9 same bytes twice and `--check` writes nothing | yes: the stub has no `--check` |
| T10 the real note | yes: there was no claims file |

## The three planted faults

```
== the untouched copy
the note agrees with its result files
exit 0
== fault 1: one digit of one printed value (factor 3.18 -> 3.19)
REFUSED: claim factor: the note prints 3.19, results/rank1_r2_20261210/expected_fisher.json says 3.18
exit 1
== fault 2: one byte of a result file (A4_READOUT.json, one space added at the end)
REFUSED: results/rank1_a4_20261213/A4_READOUT.json changed or is gone; claims: fit-free-h, fit-free-sd, band-sets, full-factor, full-factor-error, band-low, band-high, first-ratio, first-ratio-error, curvature-ratio, fixed-at-best
exit 1
== fault 3: one approval set to no (claim fit-free-h)
REFUSED: claim fit-free-h: not approved
exit 1
```

## Findings of both readers, with answers

| finding | grade | answer |
|---|---|---|
| O1 why the factor is about three | serious | Changed (The answer): the near-degeneracy of h and the rate evolution. The first wording was wrong and was repaired under J1 and J10. |
| O2 the deciding prior has no source | serious | Changed (The answer; the prior table): "a choice, so read the result as a curve"; "our choice; no published source". |
| O3 the simulation's rate law differs from the model's centre | serious | Changed (What must hold): said in words. No exponent is given: the registration, § 2.7, keeps the two unreconciled descriptions of that law out as numbers. |
| O4 the reason for 0.290 against 0.317 | serious | Changed (Why to doubt it): "because" is gone; the two likelihoods and the bound are named. |
| O5 by the note's own definition the full fit gives 1.10 | serious | Changed (On the tables themselves): both definitions, the width 0.017, "below the line", and the order in which they were chosen. |
| O6 two kinds of error bar | serious | Changed (Why to doubt it; figure labels): scatter against posterior, and why the scatter is narrower. |
| O7 the mean-score failure under-reported | serious | Changed (Two estimates): the second table's h and rate scores. |
| O8 the likelihood leaves out the tie | serious | Changed (Two estimates): named as one suspect, with the registered test's "unresolved". |
| O9 how the tie was cut | serious | Changed (The answer): the replacement is described; the note says no file holds the two errors. |
| O10 the matter density is fixed | serious | Changed (What must hold): said, with the factor and error for spectroscopy when it is free. |
| O11 catalogued hosts, model against simulation | serious | Changed (GLADE+ today): the note says that the simulation drew a larger share from the catalogue. The figure went out again under J2. |
| O12 the file prints a smaller Monte Carlo error | small | Changed (The answer): said in brackets, without the excluded number. |
| O13 the second table with more sets | small | Changed (The answer): added. The lead stays the 16-set value, which is the registered headline. |
| O14 no errors on the other prior widths | small | Not changed: the only errors on file are the ones known to be too small (O12); a rescaled one would be a new number. |
| O15 what 1590 and 139 stand for | small | Changed (The answer): the first table's count, and a published four-year count with its reference. |
| O16 posterior mean against best fit | small | Changed (Why to doubt it): 0.376 is marked as a posterior; the range of best fits left the note for length. |
| O17 undefined symbols | small | Changed (The model): Φ, μ, σ_hor and the arguments of f. |
| O18 a share is asked, a ratio is answered | small | Changed (What we asked): one sentence links the two. The share of lost information would be a new number. |
| O19 "the reference forecasts" unnamed | small | Changed (What we asked): one is named and cited. |
| O20 "detection check" unexplained | small | Changed (Why to doubt it): "loudness at a given mass". |
| J1 the correlation is that of the Fisher matrix, with the other sign for the errors | serious | Changed (The answer; the appendix row says so too). |
| J2 "5 % from the catalogue" is an excluded quantity | serious | Changed (GLADE+ today): the figure is dropped, on the stricter reading of the exclusion. |
| J3 the spectroscopy row without its two cautions | serious | Changed (the first table): "assumed identified (calibration “undefined”, see below)". |
| J4 "both checks look clean" hides that the test changed | serious | Changed (Two estimates): "both checks pass, but the factor is then 1.000, so it is another test". |
| J5 one digit too many | small | Changed: −3.2, +4.5 and −4.8, now read from the JSON file. |
| J6 the held fit's label in the figure | small | Changed (figure): "population held at values fitted to it". |
| J7 "just below the range" is too strong | small | Changed (On the tables themselves): "at the lower edge"; 2.16 is "outside it". |
| J8 the catalogue depth at the true h | small | Changed (What must hold). |
| J9 peculiar velocities unanswered | small | Changed (Pointed spectroscopy): the redshift error and what it allows for. |
| J10 "the reason is" against "we do not know why" | small | Changed (The answer): "In the Fisher matrix this shows as". |
| J11 "as it is today" | small | Changed (The answer): "our reading of today's GLADE+ galaxy catalogue". |
| J12 the "because" of the narrower scatter | small | Changed (Why to doubt it): "as expected when". |
| J13 one reference for "relations disagree"; inputs without a row | small | Changed (the prior table; the appendix): the reason now claims only what its reference holds. Kormendy & Ho 2013 is not added: it stands in none of the three sources this round may cite from. |

## What the derivation read found (reported, not repaired)

- **The tie between distance error and distance.** Addendum A1 (lines 75 to 78) calls it "second-order". The size is
  asserted, not derived. A later filed test cuts the tie, and the factor falls from 3.08 to 1.000. The judge grades the
  step "holds under a stated assumption". If the owner reads it as "does not hold", the word becomes NOT READY.
  The note tells this on its first page.
- **The held fit is partly circular.** The values at which the population is held were fitted to the same table at the
  true h. The note says so.
- Two round-1 statements are wrong and already corrected by the erratum. No number rests on them.

## Claims dropped, and why

- The share of hosts the simulation drew from the catalogue (5 %): the judge reads it as an excluded quantity.
- For length: the halved and doubled priors (they repeat the curve), the range of best fits over eight noise draws, the
  joint fit with twenty hosts, the ten bins of the detection check.
- Not possible from the files: the two errors behind the 1.000, and errors on the other prior widths.

## Least confident decisions

1. **"What the simulation drew" is told in words only.** The files describe its rate law in two ways that nobody has
   reconciled. The note says only that the rate "does not fall like this".
2. **The prior width of 0.5 is called "our choice; no published source".** The registration of round 1 gives an internal
   review as its source. That is blunter than the older notes.
3. **The gap with 128 sets is printed as 7.8 %.** The registration says 7.9; the file holds 7.8496.
4. **Two references rest on the garden's advisor page:** that Laghi et al. 2021, section 6.4, proposes host weighting,
   and what Zhu et al. 2024 do. Nobody opened the papers in this round.
5. **I wrote the build, the claims and the text myself.** The start prompt asks for subagents for every step that can be
   handed over; the page names an Opus executor and at most two readers, and it wins where they differ. `build.py` has
   about 335 lines where the page says about 300.

## What the note cannot show

- Why the model misses its own simulation, and why the factor falls to 1.000.
- Anything about real data, a full detector or an empty catalogue.
- That an approval still stands: the ledger is only ever added to, so an approval withdrawn by a later row does not turn
  the check red. The note says this in "How to check us".
- That the physics is right. The check compares text and files; both readers and the author's tool are AI models.

## Steps the judge did

Registration with the derivation read, and the adversarial read: both by the Fable judge, window open both times (73.4 %
and 74.1 % of the week, floor 100 for the day). No step changed tier, no third call was needed, no command was refused.

## The card

`publish-round-r1/`, id `m409-r1`, "Dark siren: the note is ready", with both questions. `preflight-r1.txt` holds the
outputs of the publish script, the lint and the size check on a throw-away copy; all exit 0.
