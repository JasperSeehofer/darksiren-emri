# Ratification of erratum 2 (the dated note of 15 December 2026)

Mission M336, round 2. This file records the author's ruling. It is append-only.

**Status: RATIFIED** by the author on review card `m336-r1` ("Dark siren: the blind test launch package"),
2026-12-15 15:37 CET.

**His answer, verbatim,** from the status log of the mission page, line of 2026-12-15 15:37 (filed by the
feedback consumer from `feedback-20261215T143717Z-3v423r`):

- **Q:** You said on 15 December that the research goes on. A dated note records your words, your new date, the laptop route for cluster steps, the workspace's end date, a corrected table name for the reader's self-check and two launch-order rules. It adds to the ratified rules and edits none. Ratify it?
- **A:** Ratify the note

## What was ratified

`results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/ERRATUM_m2_20261215.md`,
file sha256 `6f0386d9a4bf376db61c1ebac7c0abf756cdd83793bee5d2e53a8edf83bbb79e`. The copy on the card is
byte-identical. The file itself is not edited, so its header still reads PENDING-AUTHOR; this record and the
block "T-1, erratum 2 RATIFIED" in `.planning/research/THREAD.md` carry the state.

Recomputed on 2026-12-15 with `python scripts/sealed_mock/rule_block_hashes.py <file>`, equal to the values
presented in THREAD.md:

| block | sha256 |
|---|---|
| X1-criterion-3 | `bba4efbab5aa02219f1d721fd2ad83f34c844537297ca4c55e239234589ac024` |
| X2-deadline | `29a4db6cd742971487f5ad56c39bddd249655a5910b99364e4977684280e9989` |
| X3-cluster-route | `a511d78a956559e650e023e144a47eaa85e6bcd402b738289a7d87181be32b41` |
| X4-workspace | `619eb0792962b70814e1da5da2673396f131da656e6ce16ec938465fd6e2fc26` |
| X5-instrument-table | `8e94c258b07a9d7305d8b11ce16c91339f34b8d94a1f07a1fa7f5376852ac9f1` |
| X6-launch-row-order | `73d8842853a502fcedd9b27c29cc832bb29e2595e8d41786480e5113a26000d4` |
| X7-p2-pilot-and-place | `5b64aec4cdb8bca1f69ad85221b9e7331133a1f61cf2ff5c36c882b7d971260b` |

## About X7

X7's own last line reads "Ratifying this block as it stands chooses (a)." The card's summary named (a); its
question did not (`VERIFY-R1.md`, X7 line).

## A deviation of round 1, recorded

X2 was rewritten in the unratified draft (`8781b230` → `616aab20`) after the author's date answer was filed,
instead of by a further dated note, as the mission page's Scope item 2 asked. The fresh check of round 1
accepted it and asked for it to be recorded. Nothing ratified changed, and the author ratified the final text.

## Not covered

The ratification does not change E-5. How the pairing check compares columns is a separate question, on the
card `darksiren-pairing-check-rule-2026-12-15`.
