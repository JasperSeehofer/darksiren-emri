FINISHED. M344 round 1: misfit diagnosis.

**Headline.** Registered word: **POPULATION LAW IN PART; the rest: THE DRAW — on both tables**. On seed61000: reproduction
h 0.3658 ± 0.0358 (P −10.2); B1 whole law 1.23 ± 0.035 (P +14.2); B2 mass law only 1.23 ± 0.25 (P +2.0); B3 redshift law only
1.23 ± 0.036 (P +13.7). All three variants sit on h's upper prior bound. P is measured from the truth 0.73, in Laplace s.d. All
provisional, mock-internal. Beside: round 3's 0.366, M329's 0.376 ± 0.042, M342's golden 0.7264.

**Do not take the word as the cause: the round tested the wrong drawing law.** The mission page says the frozen tables came from
`Model1CrossCheck.emri_distribution` (`main.py:1133–1155`). Those lines belong to the injection campaign. The tables came from
`data_simulation`, which draws hosts with `draw_mixture_hosts` (commit `03cfe80`). I found this in the start checks, wrote it into
the registration before any number (§ 2.2), and ran the registered design unchanged.

**What the evidence points to, as an unregistered candidate: the detection model.**
- With the law the tables were drawn from in the likelihood (its catalogue-completeness factor neglected), h still runs to 1.23.
- The fitted detection predicts dark hosts too light: median log M 5.44 against 5.58 in the table; on seed62000, 5.34 against 5.58.
- The detection check (A3) is outside all 32 model-drawn sets on both tables (KS 0.134 and 0.100 against 0.037 and 0.034).

It is not isolated, and no repair was tried.

## Least-confident decisions

| # | taken | alternative | what would change my mind |
|---|---|---|---|
| 1 | Ran the registered design although its premise was wrong | stop at item 0 as a failed start check; I read "equal, or the difference named" as allowing the round to go on | an overseer ruling that a wrong premise is a miss |
| 2 | Added rows for the true drawing law, labelled not registered; derived in D6 before code, the dark-hosts-only row added after the results | leave them out | nothing; they decide nothing |
| 3 | Laplace s.d. and P reported at the prior bound, where they are formal | call B1–B3 NOT READ; the registration does not say so for a bound. Then the word would be NOT SEPARATED | a ruling on fits at a bound |
| 4 | Doubled both axes of the α grid in the control | redshift nodes only | nothing: both pass by far |

## What the rules got wrong (for the next registration)

- "PART" covers f ≥ 0.8 with \|P\| > 3, so a fit that overshoots the truth by 0.5 reads as partial success. The same rule
  gives B2 "REMOVES" at h = 1.23, because its s.d. there is 0.25.
- "Exceeds all 32" on two marginals fires by chance about 6 % of the time. It fired here by 4 % (0.0336 against 0.0323).

## Budget

Declared 2.0 M, cap 2.6 M. Meter: 275 k at item 0, 344 k before item 1, 464 k before R and D6, 700 k at the code, 883 k before
seed62000, 920 k before the read-out, 1.12 M after it, 1.41 M at 19:22 when I went to N, 1.54M at 19:25 before this commit. Wall under 1 h of 8 h.

## Items

| item | state | commit |
|---|---|---|
| 0 start checks; D5 APPROVED row | all pass; ledger row 138 | `164cf0aa` |
| 1 amendment A1, md5 `270524de9baa33cc6ec753e86a7fa51c` | fresh read: CONSISTENT, four nits | `10d1e205`, `b795f1c6` |
| R registration, md5 `8014d37f02bc98e2e2088800a49d9697` | before any number | `ded4ea44` |
| D6 and its PENDING-AUTHOR row | before any code | `1cf0dabf` |
| 2 control and reproduction | hold | `7c0b2d05`, `beaf0923` |
| 3 variants, self-checks, checks A1–A3, H4, seed62000, beside rows | done, nothing cut | `cedf6775`, `87a74583` |
| 4 read-out and figure | done | `3c179c0e`, corrected in this commit |
| N THREAD block, suite, report, card | done | `87320969`, this commit |

## Fits

| table | fit | h | s.d. | P | P_LR | share f | reading |
|---|---|---|---|---|---|---|---|
| seed61000 | reproduction | 0.3658 | 0.0358 | −10.2 | −5.2 | 0 | |
| seed61000 | B1 | 1.23 (bound) | 0.035 | +14.2 | +22.3 | 2.37 | PART |
| seed61000 | B2 | 1.23 (bound) | 0.248 | +2.0 | +11.3 | 2.37 | REMOVES |
| seed61000 | B3 | 1.23 (bound) | 0.036 | +13.7 | +14.2 | 2.37 | PART |
| seed62000 | reproduction | 0.3169 (starts differ by 0.006) | 0.0329 | −12.6 | −6.5 | 0 | |
| seed62000 | B1 | 1.23 (bound) | 0.034 | +14.9 | +24.2 | 2.21 | PART |
| seed62000 | B2 | 1.23 (bound) | 0.132 | +3.8 | +14.4 | 2.21 | PART |
| seed62000 | B3 | 1.23 (bound) | 0.035 | +14.1 | +12.4 | 2.21 | PART |

- **Control C0:** ln L moves by 2e-7 (event grid) and 5e-5 nat (α grid); distances agree to 2.2e-7; the tabulation to 3.7e-8.
- **Self-checks** (8 sets each, seed61000 calibration): offsets −0.001, +0.026, +0.016 against tolerances 0.019, 0.063, 0.017. All hold, B3 narrowly.
- **Predictive checks,** KS on seed61000 / seed62000: redshift 0.083 / 0.100, source mass 0.309 / 0.463, detection 0.134 / 0.100; all outside all 32 sets.
- **H4 test:** log M 0.0336 (largest reference 0.0323), z 0.0243 (0.0471). It ran without a catalogue file, GPU or network, about 5 s per sampler. It does not depend on the table, so seed62000 does not repeat it.
- **Predictions missed:** the word (I predicted DETECTION MODEL), H4 (none outside), B2 on seed61000 (not REMOVES). The rest held.

## Runs and host

- 28 gated runs, 18:40 to 19:20, 40 minutes elapsed against the 4 h stop. Longest 293 s, none killed, none re-run, no pause.
- Peak memory of the numerical chunks 407 MB; a first test run peaked at 626 MB, cut to about 440 MB before any chunk ran.
- The fast suite ran under `nice` and `timeout 45m`, not in a memory-limited scope. So did the ten new tests, re-run for the precheck.
- No command was refused. Two top-tier helpers (amendment read, adversarial read of the read-out); no Sonnet helper.
- The adversarial reader found five text defects and none that changes the word. All five are fixed. Two sets of numbers in the
  read-out are the reader's and have no chunk file; they are marked.

## Close-out checks

- `main` (`1e446e08`) was already in the branch, so there was nothing to merge.
- Fast suite: 2,100 passed, 31 skipped. `ruff` and `mypy` clean on the three new files.
- Freeze tree `71acb98b…`, dirty count 0. Against `main`: added files, plus appends to THREAD.md and the ledger, no line removed.
- M342's registration and files unchanged.

## What this round cannot show

The cause as a registered finding; whether a repaired detection model brings h back; the production detection probability
(cluster only); anything about real data; M342's calibration word, which stays "undefined".

## For the author

- **[RULE]** Approve the method addendum D6: card `m344-r1`, Q1. Until then every number here is provisional.
- **[RULE]** Whether the registered word may be quoted at all, given the wrong premise. I suggest not without this paragraph's caveat.
- **[DO]** A next round: the same likelihood with the production detection probability and the `draw_mixture_hosts` law, and a rule
  that asks whether h lands at 0.73. It needs the cluster's injection pool.
- **[RULE]** Amendment A1, for later rounds: each registration should say which fits the grid check covers (the fresh read's nit).
