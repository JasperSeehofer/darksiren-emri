# Adversarial read of paper/rank1_note/NOTE.md (research judge, round 1, 2026-12-22)

Read: the note with its appendix, `figure.svg`, the registration, `READ-OUTSIDER.md`, `ANSWERS.md`, and the result,
derivation, approval and ledger files listed at the end. I have no shell: nothing was run, no hash computed, no
word counted. I share a model family with the note's author and with the registration's judge; see the end.

**Result: no fatal finding, 4 serious, 9 small.** Every number I could follow sits at its pointer. The faults are
one wrong physics sentence, one number that sits close to an exclusion, two cautions missing where the reader
needs them, and small wording points. Lines are those of `paper/rank1_note/NOTE.md` unless a file is named.

## Serious

**J1. The "correlation of −0.992" has the wrong sign for what the sentence says.** Line 17: "h and the evolution
of the event rate with redshift have a correlation of −0.992." The pointer (`A2_SETTLE.json`
`/tables/seed61000/K16/corr_hk_OPG`) is the off-diagonal of the Fisher matrix, normalised:
−168.7 / √(659.3 × 43.90) = −0.992 (`EXPECTED_FISHER_READOUT.md:41`). That is the correlation of the two scores.
A physicist reads the sentence as the correlation of the two parameters, which comes from the inverse matrix and
has the opposite sign (a matrix with a negative off-diagonal has an inverse with a positive one; with the prior
added its size also drops below 0.992). The number is at its pointer; the sentence around it is wrong. It was
introduced by the answer to O1. Fix, same length: "in the Fisher matrix, h and the rate evolution are correlated
at −0.992". Change the appendix label (line 224) to match. Do not print the parameter correlation: no file holds it.

**J2. "the simulation drew 5 % from the catalogue" is the excluded quantity under another figure.** Line 83.
Registration § 2.3 excludes "4.8 % catalogued hosts in the mock" because no approved file holds it as a result.
The 5 % comes from `MISFIT_READOUT.md:84` and `:125`. There it is a description of the sampler ("95 % of events"
dark) inside the section headed "Beside, not registered, deciding nothing", and in the list of what the round
cannot show. ANSWERS.md gives file, pointer and approval, so the general gate of § 2.3 is met, and the digits
"4.8" are not in the text; by the letter this is not fatal. But the note states it as a plain fact about the
simulation, with no "not registered", while it marks the 1.23 from the same section that way (line 42).
Fix: "the simulation's sampler is described as drawing 5 % from the catalogue (not a registered result)", or drop
the figure and say "many more". The owner should rule whether the exclusion was meant by quantity or by digits;
if by quantity, § 2.5.6 makes this fatal and the clause must go.

**J3. The spectroscopy row on the first page carries none of its cautions.** Line 23: "pointed spectroscopy of
twenty hosts | 0.0022 | 0.0022 | 1.001 | 0.003". Rule 9 wants golden events quoted with "undefined", its reason,
and the host "assumed identified with certainty"; the registration lists C19 as a first-page claim. All of that
stands near the end (lines 87–89), together with the measured widths 0.0037 and 0.0031 and, at line 79, the factor
1.17 with the matter density free. A reader of the first page sees the cleanest row of the table with no warning.
Fix: label the row "pointed spectroscopy, twenty hosts assumed identified (see The three catalogues)" and add to
line 87 or 89 the words "calibration undefined" in the row's footnote sense, about ten words in all.

**J4. "With the tie cut both checks look clean" hides that the test left the regime it was meant to test.**
Line 46. `GAP_CAUSE.md:40–46`: "T1 did not test 'the same information with a cleaner likelihood'; it moved the
model into a different information regime, where g is ~0", and that is why the registered branch failed. The
note gives the fall to 1.000 on line 29 but does not connect it here, so the sentence reads as support for the
suspect. Also the cut gap is not zero within its error: −0.00024 ± 0.00009 (`GAP_CAUSE.json` `/T1`). Fix: replace
the sentence by "With the tie cut both checks pass, but the factor is then 1.000, so this is not the same test;
the registered reading was 'unresolved'." About ten words more.

## Small

**J5. More digits than registered.** Line 46: "−3.19 standard errors". § 2.2 (N2) and fault F1 print −3.2;
rule 17 allows no more digits than § 2.2. Fix: −3.2. (+4.45 and −4.79 entered through ANSWERS.md at file
precision; for one style print +4.5 and −4.8, as F1 does, or leave them and say so in ANSWERS.md.)

**J6. C16 in the figure lacks its second half.** `figure.svg:34`: "the simulation, population held, posterior".
Rule 6: never without "those values were fitted to the same table at h = 0.73". The text has it (line 38), the
figure does not. Fix: label "population held at values fitted to this table" or add it to the caption (line 31).

**J7. "just below the range" is stronger than the file.** Line 48: "2.48 ± 0.06 … just below the range 2.54 to
4.46". The lower edge has its own bootstrap interval, 2.258 to 2.841 (`JOINT_LIKELIHOOD_READOUT.md:39`), and the
value is one Monte Carlo error from the edge. The like-for-like comparison is the curvature: 2.16, "outside"
(`:56`), and the note gives 2.16 without saying so. Fix: "at the lower edge of the range"; and "The curvature,
the range's own estimator, gives 2.16, outside it." Six words more. No new number.

**J8. An assumption of Part 1 is missing.** Step a4: the catalogue depth is evaluated at the true h
(`rank1_information_budget.md:139`). Line 79 lists the other assumptions, not this one. Fix: add "The catalogue's
depth is computed at the true h." Seven words.

**J9. The outsider's remark on peculiar velocities has no answer.** `READ-OUTSIDER.md:143–144` ("the note does
not mention them. It should."). It was not numbered, so ANSWERS.md has no line; § 2.5.3 asks one per finding. A
file holds the answer: `.planning/missions/M192/PREREGISTRATION_RANK1.md:118`, "spec-z σ_z = 0.001(1+z) (peculiar
velocity ≈ 300 km/s)"; A5 `:19` confirms 0.001(1+z). Fix: on line 87 add "with a redshift error of 0.001(1+z),
set to stand for peculiar velocities", and a row in the appendix and in the second table of ANSWERS.md. If the
number is left out, give the remark a "not changed" line.

**J10. "The reason is a near-degeneracy" claims more than is known.** Line 17. The degeneracy is how the matrix
produces the factor; line 29 then says the factor falls to 1.000 under another error scaling and "we do not know
why". The two sentences pull against each other. Fix: "In the matrix this shows as a near-degeneracy". Same length.

**J11. "for the GLADE+ galaxy catalogue as it is today" comes close to rule 1** ("never called the property of
a real catalogue"). Line 15. Membership is modelled, 0.02 % rests on the note's own reading (line 83). Fix: "for
our reading of today's GLADE+ catalogue". Same length.

**J12. The explanation of 0.061 is stated as fact.** Line 37: "it is narrower than the forecast error because
the truth sits at the centre of the priors". The file says this of the over-coverage, as an expectation
(`JOINT_LIKELIHOOD_READOUT.md:41`); for the scatter the support is the outsider's own arithmetic, which
READ-OUTSIDER.md itself bars from the note. The physics is sound. Fix: "as expected when the truth sits …".

**J13. Sources of two priors are thinner than the registered ones.** Lines 76–77 cite only Reines & Volonteri
(2015) for "published relations disagree"; the registered source is that paper against Kormendy & Ho 2013
(`PREREGISTRATION_RANK1.md:104–105`). One paper cannot disagree with itself. Fix: "published relations disagree
(compare Reines & Volonteri 2015 with Kormendy & Ho 2013)" and one reference line, or "its scatter and
normalisation differ from other published relations". Also: the centres 7.45 and 0.55 dex, the threshold 20, and
139 have no appendix row, though files hold them (`JOINT_LIKELIHOOD_READOUT.md:76`; prereg `:68`, `:132`). Add
the rows; the appendix does not count against the word limit.

## Outsider's findings: were they answered well?

O2, O4, O5, O7, O9, O10, O12, O13, O15, O16, O17, O18, O20: answered, and the text matches the files.
O1: answered, but the answer brought in J1 and J10. O8: answered, but see J4. O11: answered, but see J2.
O6: answered; see J12 and J6. O3: the words "a rate that does not fall like this" (line 79) are safe under both
unreconciled descriptions of the simulation's rate (exponent 0 in `MISFIT_READOUT.md:84`, about +1.3 in
`EXPECTED_FISHER_READOUT.md:72`); it stands far from "we do not know why" (line 35), which I accept at this length.
O14: "not changed" is right about numbers, but a sentence without a number was possible ("the errors at the other
widths are not known"). Small; I do not insist. O19: see "Could not check".

## Model section against derivation and code references

Rate, per-dex mass function, kink (s + 0.5 below 10⁵), event likelihood, normaliser, detection, mixture and the
two widths agree with `rank1_information_budget.md:18–34, :55–59, :76–78` and with steps a1–a4, b1, b3 of the
registration. The outer-product form follows A1 as the registration records it (b1). Not stated in the note, and
not required at this length: the mass range 10⁴ to 10⁷ of φ, that μ is a quadratic in ln M_z, the fixed slope of
the black-hole–galaxy relation. I found no formula that differs.

## Exclusions (§ 2.3) and wording rules (§ 2.4)

Absent, as required: round-1 numbers, POSTHOC_REGULARITY, ± 0.025 and ± 0.03 as the error of 3.18 (line 15 says
only "one that is too small"), the misfit round's registered word, "calibrated on this table", (1+z)^1.3, any
percentage of H₀, the withdrawn headline, any claim to be first. "4.8 %": see J2.
Rules 1–5, 7, 8, 11–16 hold as I read them: 3.18 stands with 0.28, the curve, the crossing, "inside this model",
N1 and N5 (lines 15, 27–29); the misfit is announced before the number (line 13) and told in the registered words
(line 35); no sentence makes the population law, the draw or detection the cause; C20 stands with N7 and "at the
wrong h"; all eight limits are on line 50; the README sentence is quoted exactly (`README.md:19–20`); the five
approval quotes and dates match ledger lines 132, 135, 136, 138, 140. Rule 6: J6. Rule 9: J3. Rule 17: J5.
Rule 10: the width 0.0026 with the matter density free is given for spectroscopy only (line 79); the other two
are in `EXPECTED_FISHER_READOUT.md:79, :83` (0.1243, 0.1196). I count that as within the rule's purpose and do
not grade it. The figure: I recomputed the positions of all eight marks from the SVG coordinates; curve, error
bar (± 0.28), line at 1.30, and the three fits with their bars are drawn to scale. C21 and the golden fit are
left out of the figure, which rule 16 allows.

## Words

Repairs J3, J4, J7, J8, J9 add about 45 words; J1, J2, J5, J10, J11, J12 are neutral. What may go, in this order:
"A short note for a colleague to check." (line 3, 8 words); "Three things move the factor:" (line 25, 5); the
third bullet of "What would change our mind" (line 97, 12; the missing control is already a named limit on
line 50); "Deeper:" (line 85, 1); and, only if still needed, the sentence on eight noise draws (line 40, 15).
Do not cut: the bracket on the Monte Carlo error (answers O12), line 91 (rule 13), "one reviewer's judgement".

## Numbers I checked (by reading the files; nothing was run)

- `A2_SETTLE.json`: 3.18, 2.79, 12.4 %, −0.992 (K16); 3.08 ± 0.10, 7.8 ± 3.2 % (K128; 0.078496 rounds to 7.8, so
  ANSWERS.md is right against the registration's 7.9); 3.05 ± 0.15, 10.8 ± 3.5 % (second table); "unsettled".
- `A4_READOUT.json`: 0.376, 0.042, 2.48 ± 0.06, 0.017, 2.54, 4.46, 32, 1.10 ± 0.03, 2.16.
- `GAP_CAUSE.json` and `.md`: 3.08, 1.000, −3.19, +4.45, −4.79, "unresolved"; no key holds the two widths
  behind 1.000, as line 29 says.
- `JOINT_LIKELIHOOD_READOUT.json`: 0.719, 0.038, 1.09 ± 0.03. `.md`: 0.730 ± 0.061, +0.82, −0.43, 0.365–0.367.
- `MISFIT_READOUT.md`: 0.73, 0.309/0.083/0.134, 0.037/0.040/0.037, 0.290, 0.317, the bound, 1.23, 5 %.
- `EXPECTED_FISHER_READOUT.md` (the text beside `expected_fisher.json`): the five curve points, 0.122, 0.121,
  3.23, the three catalogue rows, the shares 0.999/0.989/0.003, 0.02 %, 72 %, 1.40, 3.19, 1.17, 0.0026, 5.40,
  −1.45, −1.40, 3.0, 16, 1590, tolerance 0.10.
- `GOLDEN_READOUT.md` and `.json`: 0.0023, 1.002, UNDEFINED and its reason, 0.0037, 0.0031, 0.016–0.067.
- `RANK1_APPROVAL_20261210.md:34–38`: "about 0.28", 1.30. Prereg `:100–106, :118, :131–132`: prior widths and
  sources, 139 and Pozzoli et al. 2023, threshold 20.
- By hand from the rounded matrix: the −0.992 of J1 and its sign.

## Could not check

- The word count (limit 1,800 without the appendix). By eye the body is close to the limit. The executor counts
  before and after the repairs.
- `expected_fisher.json` itself: I read its read-out, not the JSON, so the pointer paths in appendix lines
  133–168 and 230–232 rest on the outsider's check and on `build.py --check`. The same for
  `/headline/map/theta/2`, the `MISFIT_READOUT.json` paths, and the `GOLDEN_READOUT.json` paths other than
  `/verdict/calibration_word`.
- The sha256 starts (lines 237–250), the commit `c8d70d9f`, that the two commands on lines 104–105 run and pass.
- "for example Laghi et al. 2021" (line 7) as a forecast whose catalogue may not hold the typical host, and
  "section 6.4" (line 91): no file I opened says it, and I have no network. Someone who has the paper confirms it.
- The arXiv numbers of the eight references beyond those the derivation and the registration print (Pozzoli is
  in the prereg; `paper/references.bib` has no entry for it, which does not matter for a note with its own list).
- Whether the simulation decides detection on the noise-free signal, and the exact law its hosts were drawn
  from: the simulation code is outside what I may open.
- Why the factor falls to 1.000. No file explains it. The note says so.
- Shared model family: the note's author, the registration's judge and I are the same kind of reader. That
  weakens my check of the wording rules and of Part 1 most, since I am likely to accept the same phrasing and
  the same derivation steps that the earlier calls accepted. It weakens the number checks least. The outsider's
  read is the independent one for tone; no independent reader has checked the derivation.

## The word, by § 2.6

No derivation step behind a first-page claim fails. No claim fails at its pointer. No finding is fatal as graded.
**Nothing stands in the way of READY once J1–J13 each have a line in ANSWERS.md, changed or not changed, and the
count stays within 1,800.** One condition: J2 needs the owner's reading of the exclusion. If he reads it by
quantity, the clause goes; that costs the note nothing it needs, so it cannot lead to NOT READY. J1 should be
changed, not argued: as written it is a wrong statement on the first page.
