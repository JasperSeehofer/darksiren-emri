# M336 reads sheet: a short read-only check of the cluster

Mission M336, round 1. Written 2026-12-15 on the brain host. For the Claude session on the owner's
laptop, in the laptop's own darksiren-emri clone, started and tasked by the owner. This sheet is all
you need. **Read-only on the cluster: nothing is submitted, moved, checked out, written or deleted
there.** You decide nothing. You commit and push nothing, on the laptop or on the cluster.

The answers are needed before the project's blind test can be prepared. Everything you read here is
at publicly known values (h = 0.73 and h = 0.67). No sealed file exists yet.

## Rules (they bind every step)

1. Every cluster command goes through `cluster/agent_ssh.sh` (`run '<cmd>'`; `poll <jobid> [secs]`); fetches use `rsync`/`scp` from `bwunicluster:` to the laptop over the same ControlMaster, one at a time (cluster skill, Retrieve results).
2. Never close the ControlMaster, never `ssh -O exit` or `ssh -O stop`, never delete `~/.ssh/cm-*`, never `pkill ssh`.
3. No `sleep` of 60 s or more inside a remote command. No parallel ssh fan-out. At most one Slurm query per 30 s.
4. A missing socket means: the owner must log in. Write `STOP.txt`, tell him, stop. Never re-authenticate, never retry in a variant.
5. No `git clean`, `git stash`, `checkout -f` or reset on the cluster checkout. No commit or push there.
6. `ws_extend`, `ws_allocate`, restoring or moving data are the owner's acts.
7. No password or one-time code is ever written anywhere.
8. Never list, open or copy anything under `~/.sealed/` or inside a directory named `t1_m2_*` (none exists yet; the rule holds from now on).
9. A refused command is never retried in any variant; log it and stop that step.
10. Never run `scripts/sealed_mock/draw_sealed_h.py` `draw` or `unseal`, from any checkout or copy, and never pass it through `agent_ssh.sh`. The draw and the unseal are the author's own acts, in his own terminal.

**When you stop everything.** Write `STOP.txt` with the reason (which step, the exact message), copy
it with `scp` to `/home/ops/handover/M336/from-laptop/` on the brain host (`ops@10.44.0.1`), tell the
owner, and do nothing further. Stop everything for: no login socket; the brain host not reachable; an
md5 of this sheet that does not match `READS_SHEET.md.md5`. When the owner has resolved a stop, rename
the file to `STOP_<step>_resolved.txt`.

**When one step stops.** A refused command or a missing file stops that step only: log it and go on
with the next step.

## How to record

- Keep one text file, `~/m336_reads/READS.txt`. Write it with your own file-writing tool, never with
  a cluster command. For every command below, record: the step name, the command, the expected value
  where one is given, the full output, and one word: `MATCH`, `MISMATCH` or `READ` (no expectation).
- **A mismatch in R-2 is serious but is not yours to solve.** Record `MISMATCH`, never change an
  expected value, never look for another copy, and carry on with the other reads.
- Run the steps in the order below, one command at a time, from the root of the laptop clone.
- Every `run` line has single quotes around the whole remote command. Keep them, so that `$WS` and
  `$USER` are filled in on the cluster and not on the laptop.

## R-0. Cluster state (an ADDITION to the reads approved on 2026-10-20; read-only)

```
cluster/agent_ssh.sh run 'true'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git branch --show-current'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD:darksiren_emri'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git status --porcelain -- darksiren_emri | wc -l'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git status --porcelain | grep -v "^??"'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git worktree list | wc -l'
cluster/agent_ssh.sh run 'squeue -u $USER -h | wc -l'
cluster/agent_ssh.sh run 'ws_list emri2'
```

Expected: HEAD `d9e501790fdc2f451664d6c3027f0ed774d35ab8` on `fix/p32d-classg-venue-repair`; tree
`71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`; dirty count 0; one modified tracked file
(`cluster/graph1_s0b_truth_hbounds060.sbatch`, the owner's); 1 worktree; workspace `emri2` ending
2027-02-11 with 2 extensions. A different value is recorded, not corrected.

## R-1. Size and cost of the earlier simulation (approved 2026-10-20)

Let at least 30 s pass after the `squeue` above before the `sacct` line.

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls $WS/run_20260729_seed61000/simulations/ | head; ls $WS/run_20260729_seed61000/simulations/run_metadata_*.json | wc -l'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; sacct -j 6090909,6090910,6090911,6090912 --format=JobID,JobName%20,State,Elapsed,AllocTRES%40 -X'
```

Expected: none on record; mark both `READ`. (The four job ids belong to the h = 0.67 run, not to
seed61000. Run the line as it is.)

## R-2. File fingerprints after the workspace move (approved 2026-10-20)

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; cd $WS/injection_pool_mix200k_20260728 && ls -1 *.csv | wc -l && ls -1 *.csv | sort | xargs md5sum | md5sum'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; md5sum $WS/run_20260729_seed61000/simulations/prepared_cramer_rao_bounds.csv'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; md5sum ~/darksiren-emri/darksiren_emri/galaxy_catalogue/reduced_galaxy_catalogue.csv'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; md5sum $WS/run_20260729_seed64000_h0p67/simulations/prepared_cramer_rao_bounds.csv'
```

Expected, in order:
1. `707`, then `75f4030d5d3b0405fd948049bef5767e`
2. `9a1f2a14384a9281c97ca3be312ddaab`
3. `c52c13b5cab61f6b3f04bbe202550969`
4. `8e9253fef42f574c569a04a3e19299ab`

## R-3. Seeds of the pool (approved 2026-10-20)

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; grep -h -m1 -i "seed" $WS/injection_pool_mix200k_20260728/../*mix200k*/*.out 2>/dev/null | head; ls $WS | grep -i mix200k'
```

Expected: none on record; mark `READ`.

## R-3b. Where tasks 0 to 19 of the pool came from (an ADDITION; read-only)

Skip R-3b only if R-3 printed the base seed of the run that made tasks 0 to 19. If in doubt, run it.

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls $WS | grep -i -E "mix200k|inject"'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls -l $WS/injection_pool_mix200k_20260728 | head -5'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; head -2 $WS/injection_pool_mix200k_20260728/injection_h_0p73_task_0.csv'
```

The first line lists the run directories. The second shows whether the pool's files are links, and
into which run directory. The third shows the header line and the first row (with its `code_rev`).

Now choose the source directories, and write in `READS.txt` why:
- if the second command shows links: the one directory that `task_0` links into;
- if it shows plain files: the directories of the first list whose names end in `_seed54000` and
  `_seed51000` (the project's records name both as the possible source). If neither is there, record
  that and go on with R-4.

For each chosen directory (at most two), put its name in place of `<DIR>`. Never a name that starts
with `t1_m2_`.

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls $WS/<DIR>/run_metadata*.json $WS/<DIR>/simulations/run_metadata*.json 2>/dev/null | wc -l'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; grep -H "" $WS/<DIR>/run_metadata_0.json $WS/<DIR>/run_metadata_19.json $WS/<DIR>/simulations/run_metadata_0.json $WS/<DIR>/simulations/run_metadata_19.json 2>/dev/null'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls -v $WS/<DIR>/logs/*.out | head -1; ls -rv $WS/<DIR>/logs/*.out | head -1'
```

The last command prints the first and the last `.out` file of the array. Put each of these two
paths in place of `<OUT>`:

```
cluster/agent_ssh.sh run 'grep -H -E "seed|BASE_SEED|Inj Steps|H Value|mixture" <OUT>'
```

Expected: none; mark `READ`.

## R-4. One results table (an ADDITION; read-only fetch)

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; ls -d $WS/run_20260902_graph1_headrebaseline_iiib'
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; md5sum $WS/run_20260902_graph1_headrebaseline_iiib/simulations/diagnostics/event_likelihoods.csv'
```

Expected md5: `8e6a2c18dc5838dd1d52641589243672`. **Only if it matches**, fetch that one file:

```
rsync -avL --mkpath bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/run_20260902_graph1_headrebaseline_iiib/simulations/diagnostics/event_likelihoods.csv ~/m336_reads/anchor_iiib_event_likelihoods.csv
md5sum ~/m336_reads/anchor_iiib_event_likelihoods.csv
```

If the directory is absent or the md5 differs: record it, fetch nothing, never search the workspace
for another copy.

## R-5. Twenty pool files (an ADDITION; read-only fetch)

```
cluster/agent_ssh.sh run 'WS=/pfs/work9/workspace/scratch/st_ac147838-emri2; cd $WS/injection_pool_mix200k_20260728 && md5sum injection_h_0p73_task_{0..19}.csv'
rsync -avL --mkpath bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/injection_pool_mix200k_20260728/injection_h_0p73_task_{0..19}.csv ~/m336_reads/pool_of_record_t0-19/
md5sum ~/m336_reads/pool_of_record_t0-19/injection_h_0p73_task_{0..19}.csv
```

(The two laptop lines need `bash` or `zsh`, which fill in `{0..19}`.) Put the first command's output
into `READS.txt` and, unchanged, into the file `~/m336_reads/pool_of_record_t0-19/MD5_cluster.txt`,
with your file-writing tool. The fingerprints of the third command must equal it, 20 of 20.

## Hand back (from the laptop to the brain host; nothing here touches the cluster)

When `~/m336_reads/READS.txt` is complete, copy the fetched files, then the record. Leave the first
path out if R-4 fetched nothing.

```
rsync -avL ~/m336_reads/anchor_iiib_event_likelihoods.csv ~/m336_reads/pool_of_record_t0-19 ops@10.44.0.1:/home/ops/handover/M336/from-laptop/reads/
scp ~/m336_reads/READS.txt ops@10.44.0.1:/home/ops/handover/M336/from-laptop/READS.txt
```

Last of all, write a short `~/m336_reads/READS.DONE` with your file-writing tool (date and time,
which steps ran, every mismatch, every refused command, how many files were copied) and copy it:

```
scp ~/m336_reads/READS.DONE ops@10.44.0.1:/home/ops/handover/M336/from-laptop/READS.DONE
```

Then tell the owner in two lines what matched and what did not, and end.
