# Answers to the two attacks on the note

One line per finding: changed (where) or not changed (why). Sections are those of `paper/rank1_note/NOTE.md`.

## The outsider's read (`READ-OUTSIDER.md`: no fatal, 11 serious, 9 small)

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

Numbers that entered the note after the registration (its § 2.3 asks for file, pointer and approval):

| number | file | place | approval |
|---|---|---|---|
| −0.992 | `results/rank1_r2_20261210/a2_settle/A2_SETTLE.json` | `/tables/seed61000/K16/corr_hk_OPG` | A-R2 |
| +4.5, −4.8 | `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json` | `/T0_A2/seed62000/0`, `/T0_A2/seed62000/1` | A-R3 |
| 0.017 | `results/rank1_a4_20261213/A4_READOUT.json` | `/F_A4/sigma_A4` | A-A4 |
| 1.17, 0.0026 | `results/rank1_r2_20261210/expected_fisher.json` | `/robustness_seed61000/pointed spectroscopy (N=20)/Om_free/R`, `/marg` | A-R2 |
| 139 | `results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md` | line "N139_scaled = …" | A-R2 (input) |
| 20 | `docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` | line "SNR = 20 d_hor/d_L" | A-R2 (input) |
| 0.001 | `docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md` | line "σ_s = 0.001(1 + z_i)" | A-RK3 (input) |
| 7.45, 0.55 | `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md` | row "fiducial (prior centre)" | A-R3 (input) |

The registration's 7.9 % (gap with 128 sets) is printed as 7.8: the file holds 0.07850 (0.078496), which rounds to 7.8.
Registered claims that the note does not use, for length: N12's halved and doubled priors (they repeat the curve), N8's
range over eight noise draws, N9's joint fit with twenty hosts, N11's ten bins (the lead itself is told).

## The judge's adversarial read (`READ-ADVERSARIAL.md`: no fatal, 4 serious, 9 small)

| finding | grade | answer |
|---|---|---|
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

For room went out: "A short note for a colleague to check", "Three things move the factor", and two bullets of "What would
change our mind" (the empty-catalogue control stays a named limit; the width 0.122 stays in the answer).
