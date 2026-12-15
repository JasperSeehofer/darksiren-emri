# M336 round 1, CHECKPOINT-1: the reads sheet is handed over

Written 2026-12-15 by the round's executor. The round goes on after this file; it does not wait.

## Decisions I am least confident about (before item 2)

1. **The ratified pairing check cannot pass as worded. This needs the author before the small test
   pool runs.** Block E-5 matches rows on "every column except `h_inj`, `luminosity_distance` and
   `SNR`". Read from the repo, not from the cluster:
   - every pool row carries `code_rev`, the commit that generated it (`darksiren_emri/main.py`,
     `_INJECTION_COLUMNS`). Tasks 0–59 carry `a9f29e82`
     (`exec/r-timeout-selection/DESIGN_GATE_Q1_computability_rev2.md`, finding A1). A pool generated
     now carries another commit, so no row can match;
   - tasks 0–59 lack `t_plunge_yr` and `p0` (`PILOT3_READOUT.md`, setup; `ACCEPTANCE_REPORT.md`,
     pool-delivery facts). A pool generated now has both.

   So the literal check reads 0 % matched, "P2 FAILED (unpaired)", and sends T-1 to the 250 GPU-h
   path for a bookkeeping reason.
   - *What I do:* the gate script applies E-5 literally, and also prints, marked "not
     verdict-bearing", the fraction matched on the draw columns both sides have. The fix is a [RULE]
     for the author in REPORT-R1. I do not write it into the erratum as a rule.
   - *Alternative:* write the correction into the dated erratum now, for the same tap.
   - *What would change my mind:* the overseer asking for that, as it would change a ratified rule.
2. **Which run made tasks 0 to 19.** The repo holds two answers: seeds 54000–54059, 100 events per
   task, mixture on (`PILOT3_READOUT.md`, the run whose files lack the two columns), and
   `…_seed51000` (the design gate above). The first fits the `code_rev` and the missing columns. The
   sheet reads both directories if the pool's files are not links. Nothing is guessed.
   - *Alternative:* take 54000 from the repo record. *Would change my mind:* the metadata's seed,
     commit and stratum counts agreeing with the fetched files.
3. **R-3b reads the first and the 20th `run_metadata` file whole**, not only the seed lines. They are
   at the public h = 0.73, and the stratum counts in them identify the source run.

## What was handed over

`/home/ops/handover/M336/to-laptop/`: `READS_SHEET.md`, `READS_SHEET.md.md5`, `READS_SHEET.DONE`
(written last). A copy is in `.planning/missions/M336/handover/`. It holds the approved reads R-1,
R-2, R-3 as worded, and four labelled additions: R-0 (cluster state), R-3b (source of tasks 0 to 19),
R-4 (one results table, fetched only if its fingerprint matches), R-5 (20 pool files). It submits
nothing and writes nothing on the cluster. 21 files are copied here at most.

## The line the owner gives his laptop session

(after the overseer's check of the sheet, and only from the card that names the additions)

```
Fetch /home/ops/handover/M336/to-laptop/READS_SHEET.md from the brain host (ops@10.44.0.1), check it against READS_SHEET.md.md5, then do exactly what it says: read-only on the cluster, nothing submitted, results only into /home/ops/handover/M336/from-laptop/ there.
```

## What the round does next

The dated erratum, then the small test pool's job and sheet, the pairing gate with its tests, the
launch plan, then one look for `READS.DONE` with at most three waits of ten minutes, then the close.
