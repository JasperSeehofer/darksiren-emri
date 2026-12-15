# The cluster reads of 15 December 2026, checked in

Mission M336, round 2, 2026-12-15. The owner's laptop session ran `READS_SHEET.md` between 15:39:25 and
15:41:03 CET, after his answer "Give it the line" (card `darksiren-cluster-reads-2026-12-15`). This record is
made on the brain host from the files it handed back; no cluster command was run here.

**Result: 31 steps recorded, 14 MATCH, 0 MISMATCH, 17 READ. No red line. R-2 is green, so nothing stops T-1 here.**

## What arrived, and the fingerprints

The sheet's 31 commands (with its placeholders filled in as it says) all stand in `READS.txt`, and no other
command does. The three hand-back copies are not logged there; the files themselves show they ran. The
folder holds `READS.txt`, `READS.DONE`, and under `reads/` the anchor table, the 20 pool files and
`MD5_cluster.txt`. Nothing else was there.

| check on the brain host | result |
|---|---|
| `READS.txt` against `READS.DONE` | `7c04ea26db292d8c7375747e9d39076d`, equal |
| 20 pool files against `MD5_cluster.txt` | 20 of 20 |
| `MD5_cluster.txt` against the R-5.1 output in `READS.txt` | identical |
| 20 pool files against `POOL_MANIFEST.md5` (itself `75f4030d5d3b0405fd948049bef5767e`, E-1) | 20 of 20 |
| anchor table | `8e6a2c18dc5838dd1d52641589243672`, as X5 names it |

Copied here byte for byte: `READS.txt`, `READS.DONE`, `MD5_cluster.txt`. The data stays in
`/home/ops/handover/M336/from-laptop/reads/`, read-only, pinned by the fingerprints above.

## Read by read

Line numbers are lines of `READS.txt` in this folder.

| read | expected | key output, verbatim | result |
|---|---|---|---|
| R-0.1 login | none | (empty, exit code 0) | READ |
| R-0.2 HEAD | `d9e50179…` | `d9e501790fdc2f451664d6c3027f0ed774d35ab8` | MATCH |
| R-0.3 branch | `fix/p32d-classg-venue-repair` | `fix/p32d-classg-venue-repair` | MATCH |
| R-0.4 tree | the freeze tree | `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d` | MATCH |
| R-0.5 dirty count | `0` | `0` | MATCH |
| R-0.6 tracked changes | the owner's one file | ` M cluster/graph1_s0b_truth_hbounds060.sbatch` | MATCH |
| R-0.7 worktrees | `1` | `1` | MATCH |
| R-0.8 queue | none | `0` | READ |
| R-0.9 workspace | ends 2027-02-11, 2 extensions | `expiration date      : Thu Feb 11 21:03:35 2027`; `available extensions : 2` | MATCH |
| R-1.1 seed61000 | none | ten names of the folder (`head`), then `1` | READ |
| R-1.2 `sacct` | none | 100 × `emri-simulate    TIMEOUT` at 00:30:00 to 00:30:29; 41 × `emri-evaluate  COMPLETED` at 00:02:52 to 00:04:15; merge 00:00:27; combine 00:02:04 | READ |
| R-2.1 pool | `707`, `75f4030d…` | `707`; `75f4030d5d3b0405fd948049bef5767e  -` | MATCH |
| R-2.2 CRB, seed61000 | `9a1f2a14…` | `9a1f2a14384a9281c97ca3be312ddaab` | MATCH |
| R-2.3 catalogue | `c52c13b5…` | `c52c13b5cab61f6b3f04bbe202550969` | MATCH |
| R-2.4 CRB, h = 0.67 run | `8e9253fe…` | `8e9253fef42f574c569a04a3e19299ab` | MATCH |
| R-3.1 seeds | none | no seed line; `injection_pool_mix200k_20260728` | READ |
| R-3b.1 directories | none | includes `injection_20260728-114209_seed54000` and `injection_20260728-080420_seed51000` | READ |
| R-3b.2 links | none | `injection_h_0p73_task_0.csv -> …/injection_20260728-114209_seed54000/simulations/injections/injection_h_0p73_task_0.csv` (line 336) | READ |
| R-3b.3 first row | none | ten columns, no `t_plunge_yr`, no `p0`; `code_rev` `a9f29e82dee4d52668297459a11a2de85a1fbd22` (lines 347–348) | READ |
| R-3b.4 metadata files | none | `60` | READ |
| R-3b.5 metadata 0 and 19 | none | `"random_seed": 54000` (368), `"random_seed": 54019` (422); `"simulation_steps": 100` (371, 425); `"injection_mixture": true` (378, 432) | READ |
| R-3b.6 first and last log | none | `inject_h_0_73_6073215_0.out`, `inject_h_0_73_6073215_59.out` | READ |
| R-3b.7 log of task 0 | none | `Task Seed:     54000 (BASE_SEED=54000 + 0)`; `Inj Steps:     100` (491, 492) | READ |
| R-3b.8 log of task 59 | none | `Task Seed:     54059 (BASE_SEED=54000 + 59)`; `Inj Steps:     100` (503, 504) | READ |
| R-4.1 anchor run | none | `…/run_20260902_graph1_headrebaseline_iiib` | READ |
| R-4.2 its md5 on the cluster | `8e6a2c18…` | `8e6a2c18dc5838dd1d52641589243672` | MATCH |
| R-4.3 fetch | none | 18,380,390 bytes | READ |
| R-4.4 md5 on the laptop | `8e6a2c18…` | `8e6a2c18dc5838dd1d52641589243672` | MATCH |
| R-5.1 20 md5s | none | in `MD5_cluster.txt` | READ |
| R-5.2 fetch | none | 20 files, 324,077 bytes | READ |
| R-5.3 md5 on the laptop | equal to R-5.1 | 20 of 20 | MATCH |

R-3b.5 ended with exit code 2: the sheet's line also names two paths that do not exist. The two metadata
files it needs were read.

## What the reads settle

- **The pins after the workspace move (R-2):** pool, both CRB tables and the catalogue are unchanged.
- **The anchor table of X5 (R-4):** it exists, has the pinned md5, and is now on the brain host.
- **The workspace (R-0.9):** ends 2027-02-11 21:03:35 with 2 extensions, as X4 says.
- **The cluster checkout (R-0):** as M329 restored it. No job of the account was queued.
- **The seed question (R-3b):** the pool's task 0 is a link into the seed-54000 run, not the seed-51000 run.

## What they do not settle

- **N_tasks of the seed61000 simulation (R-1.1).** The count of `run_metadata_*.json` under its
  `simulations/` is 1. That is not a task count, so N_tasks is still not on record.
- **R-1.2 is another run.** Its job ids belong to the h = 0.67 run (seed 64000), as the sheet notes. Its
  100 simulate tasks all ended at their 30-minute limit, which is `simulate.sbatch`'s own.
- **The partition: none read.** R-1.2 has no partition column, and no other read prints one.

## Where pool tasks 0 to 19 come from: one link read, the rest inferred

- **Read:** R-3b.2 printed the link of task **0** only. It points to task 0 of the seed-54000 run.
- **Corroborated for tasks 0 and 19, from the public files:** the rows per stratum in the fetched pool files equal
  the counts in that run's metadata. Task 0: a 47, b 35, c 18 (lines 414–416). Task 19: a 57, b 20, c 23
  (lines 468–470).
- **Inferred, not read:** that pool tasks 1 to 18 are tasks 1 to 18 of the same run. It rests on tasks 0 and 19,
  on that run's 60 metadata files (R-3b.4), and on the same commit and 100 rows in each of the 20 files.
- **If the inference were wrong,** the pilot (task 0 only) would not show it. It would show as
  `FAILED (unpaired)` on the full pool.

Every one of the 20 files has 100 rows, `h_inj` 0.73 and `code_rev`
`a9f29e82dee4d52668297459a11a2de85a1fbd22`; none has `t_plunge_yr` or `p0`. 2,000 rows in all.
