# M336 P2 sheet: the small test pool (20 GPU tasks at h = 0.67)

Mission M336. For the Claude session on the owner's laptop, in the laptop's own darksiren-emri clone,
started and tasked by the owner. Written for option (a) of block X7 in `ERRATUM_m2_20261215.md`
(the checkout moves to the landed main commit, with a READY pre-flight). Option (b) is at the end and
is used **only** if the author ruled (b).

**Do not start unless all of these are true** (the overseer puts this sheet into `to-laptop/` only
then): the author ratified the dated note (done, 2026-12-15 15:37); the author ruled which columns the
pairing check compares (done, 2026-12-15 19:42: "Compare the shared columns"; the brain side applies it,
nothing in this sheet changes for it); the package and the round that applied the ruling are landed on
main and main is on `origin`; `P2_PARAMS.env` is on main. `P2_SHEET.DONE` names the landed commit.

h = 0.67 is public. Nothing here is sealed. You decide nothing about the numbers; you commit and push
nothing, on the laptop or on the cluster. You submit exactly two jobs: one task, then nineteen.

## Files in `/home/ops/handover/M336/to-laptop/`

| file | use |
|---|---|
| `P2_SHEET.md`, `P2_SHEET.md.md5` | this sheet |
| `t1_m2_p2_inject.sbatch`, `.md5` | the job script; also in the landed commit, under `cluster/` |
| `P2_PARAMS.env`, `.md5` | `BASE_SEED`, `INJ_STEPS`, `INJ_MIXTURE`, and the source of each; `POOL_CODE_REV` is for the record only, never passed to the job |
| `P2_SHEET.DONE` | written last by the overseer; holds the landed commit, 40 hex digits: `<LANDED>` below |
| `P2_PILOT_VERDICT.txt` | later, from the brain side: first line `GO` or `STOP` |

Copy them to `~/m336_p2/` on the laptop (`rsync -avL --mkpath ops@10.44.0.1:/home/ops/handover/M336/to-laptop/ ~/m336_p2/`)
and check every `.md5`. A mismatch is a stop.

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

(The output folder of this pool is named `t1m2_p2_…`, without the first underscore. Rule 8 does not
cover it.)

**Stops.** Write `STOP.txt` (step, command, exact message), copy it to
`/home/ops/handover/M336/from-laptop/` on the brain host, tell the owner, do nothing further. Stop for:
no login socket; a wrong md5; `<LANDED>` not present after the fetch; git refusing the move; a tree or
dirty count that differs; a pre-flight that is not READY; any job of the account queued or running
before stage A; a task that ends in any state other than COMPLETED; a refused command.
**Never** `scancel` a job you did not submit.

Keep a log of every command and its output in `~/m336_p2/P2_LOG.txt` (your file-writing tool).

## Step 1. State, and the owner's modified file saved

```
cluster/agent_ssh.sh run 'true'
cluster/agent_ssh.sh run 'squeue -u $USER -h | wc -l'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD && git branch --show-current && git status --porcelain | grep -v "^??"'
cluster/agent_ssh.sh run 'md5sum ~/darksiren-emri/cluster/graph1_s0b_truth_hbounds060.sbatch'
```

Expected: `0` jobs; HEAD `d9e501790fdc2f451664d6c3027f0ed774d35ab8` on
`fix/p32d-classg-venue-repair`; one modified file, `cluster/graph1_s0b_truth_hbounds060.sbatch`, md5
`9d38c63638a840456ef8d27f448648db`. Then save it outside the checkout:

```
cluster/agent_ssh.sh run 'mkdir ~/M336_restore && cp -p ~/darksiren-emri/cluster/graph1_s0b_truth_hbounds060.sbatch ~/M336_restore/graph1_s0b_truth_hbounds060.sbatch.as_found && md5sum ~/M336_restore/graph1_s0b_truth_hbounds060.sbatch.as_found'
```

## Step 2. Move the checkout (option (a))

Git **will** refuse the move while the owner's edit is in that file, because the file differs between
the two commits (M329 met exactly this on 2026-12-13). The edit is his. **Ask him in the session:**
"May I clear your edit of that one file for the length of this run? A copy is saved, and I put it back
at the end." Only on his yes:

```
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git checkout -- cluster/graph1_s0b_truth_hbounds060.sbatch'
```

Without his yes: stop. Then:

```
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git fetch origin && git cat-file -t <LANDED>'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git checkout --detach <LANDED>'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD && git rev-parse HEAD:darksiren_emri && git status --porcelain -- darksiren_emri | wc -l && md5sum cluster/t1_m2_p2_inject.sbatch'
cluster/agent_ssh.sh run 'bash ~/darksiren-emri/cluster/preflight.sh'
```

Required: HEAD equals `<LANDED>`; tree `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`; dirty count `0`;
the script's md5 equals `t1_m2_p2_inject.sbatch.md5`; the pre-flight's last block says
`VERDICT: READY ✓` (a `WARN` behind it is not a blocker). Anything else is a stop; if you stop after
the move, say so in `STOP.txt`, so that the checkout can be restored.

## Step 3. Stage A: the pilot, task 0

Fix the date token **once**, today's date as `YYYYMMDD`, and use the same token in stage B. Below it is
`<DATE>`. Put the three values of `P2_PARAMS.env` in place of `<BASE_SEED>`, `<INJ_STEPS>` and
`<INJ_MIXTURE>`. Never change them, never fill a missing one.

```
cluster/agent_ssh.sh run 'mkdir -p /pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/logs'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && R=/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE> && sbatch --parsable --array=0 --output=$R/logs/p2_%A_%a.out --error=$R/logs/p2_%A_%a.err --export=ALL,P2_DATE=<DATE>,BASE_SEED=<BASE_SEED>,INJ_STEPS=<INJ_STEPS>,INJ_MIXTURE=<INJ_MIXTURE> cluster/t1_m2_p2_inject.sbatch'
cluster/agent_ssh.sh poll <JOBID_A> 120
```

One task, one GPU, at most 30 minutes; the queue time is not on record. When it is COMPLETED:

```
cluster/agent_ssh.sh run 'cd /pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE> && md5sum simulations/injections/injection_h_0p67_task_0.csv records/record_task_0.txt'
rsync -avL --mkpath bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/simulations/injections/injection_h_0p67_task_0.csv bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/records/record_task_0.txt ~/m336_p2/p2_pilot/
```

Check the md5s on the laptop, write the cluster's list to `~/m336_p2/p2_pilot/MD5_cluster.txt`, then:

```
rsync -avL ~/m336_p2/p2_pilot ops@10.44.0.1:/home/ops/handover/M336/from-laptop/
scp ~/m336_p2/P2_PILOT.DONE ops@10.44.0.1:/home/ops/handover/M336/from-laptop/P2_PILOT.DONE
```

`P2_PILOT.DONE` (your file-writing tool, sent last), exactly these seven lines and nothing else:

```
job: <JOBID_A>
state: COMPLETED
elapsed: <hh:mm:ss>
node: <node>
partition: <partition>
date: <DATE>
landed: <LANDED>
```

## Step 4. Wait for the verdict

The brain side runs the pairing check on task 0 and writes `to-laptop/P2_PILOT_VERDICT.txt`. The file
is not there when you start to look; it comes later. Look at most every five minutes, for at most three
hours, with
`ssh ops@10.44.0.1 'head -1 /home/ops/handover/M336/to-laptop/P2_PILOT_VERDICT.txt'`.
- No file yet ("No such file or directory", or no output), or the brain host does not answer: that is
  not a verdict. Keep looking.
- The file is there and its first line is exactly `GO`: step 5.
- The file is there and its first line is anything else: no stage B; go to step 6.
- Three hours without a file: tell the owner and end; he starts you again when the verdict is there.
  The checkout stays where it is.

## Step 5. Stage B: tasks 1 to 19

```
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD && git status --porcelain -- darksiren_emri | wc -l'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && R=/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE> && sbatch --parsable --array=1-19 --output=$R/logs/p2_%A_%a.out --error=$R/logs/p2_%A_%a.err --export=ALL,P2_DATE=<DATE>,BASE_SEED=<BASE_SEED>,INJ_STEPS=<INJ_STEPS>,INJ_MIXTURE=<INJ_MIXTURE> cluster/t1_m2_p2_inject.sbatch'
cluster/agent_ssh.sh poll <JOBID_B> 120
```

HEAD must still be `<LANDED>` and the count `0`. When every task is COMPLETED:

```
cluster/agent_ssh.sh run 'cd /pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE> && md5sum simulations/injections/injection_h_0p67_task_{0..19}.csv records/record_task_{0..19}.txt'
cluster/agent_ssh.sh run 'cd /pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/simulations/injections && ls -1 *.csv | wc -l && ls -1 *.csv | sort | xargs md5sum | md5sum'
rsync -avL --mkpath bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/simulations/injections/ ~/m336_p2/p2_pool/injections/
rsync -avL --mkpath bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/records/ ~/m336_p2/p2_pool/records/
rsync -avL ~/m336_p2/p2_pool ops@10.44.0.1:/home/ops/handover/M336/from-laptop/
```

Before the last line: check all md5s on the laptop and write the cluster's list, and the single
fingerprint of the second command, to `~/m336_p2/p2_pool/MD5_cluster.txt`. The count must be `20`.
A task that ended otherwise than COMPLETED is a stop; it is not resubmitted without a new sheet.

## Step 6. Put the checkout back

Only when the account's queue holds no job of this pool (`squeue` as in step 1 prints `0`):

```
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git checkout fix/p32d-classg-venue-repair && cp -p ~/M336_restore/graph1_s0b_truth_hbounds060.sbatch.as_found cluster/graph1_s0b_truth_hbounds060.sbatch'
cluster/agent_ssh.sh run 'cd ~/darksiren-emri && git rev-parse HEAD && md5sum cluster/graph1_s0b_truth_hbounds060.sbatch && git status --porcelain | grep -v "^??"'
```

Required: HEAD `d9e501790fdc2f451664d6c3027f0ed774d35ab8`, md5
`9d38c63638a840456ef8d27f448648db`, that one modified file. Leave `~/M336_restore/` where it is.

## Step 7. Finish

Copy `P2_LOG.txt`, then write and send `P2.DONE` last (job ids, states, times, partition, nodes,
`<DATE>`, the pool's fingerprint, the restore's result, every refused command):

```
scp ~/m336_p2/P2_LOG.txt ops@10.44.0.1:/home/ops/handover/M336/from-laptop/P2_LOG.txt
scp ~/m336_p2/P2.DONE ops@10.44.0.1:/home/ops/handover/M336/from-laptop/P2.DONE
```

Tell the owner in two lines, and end.

---

## ONLY IF THE AUTHOR RULED (b): the checkout stays at `d9e50179`

Use this section only if `P2_SHEET.DONE` says `option: b` and quotes the author's exception to
CONVENTIONS C-19. Otherwise ignore it.

- Leave out step 2 and step 6. Nothing in the checkout is touched; the owner's edit stays in place.
- Run the pre-flight once and record it. It says NOT READY there (the old workspace name); that is the
  exception he granted, and it covers **only** that reason. Any other problem it lists is a stop.
- The job script is not in that commit. After the `mkdir` of step 3, copy it beside the run folder's
  logs and check its md5 there:

```
scp ~/m336_p2/t1_m2_p2_inject.sbatch bwunicluster:/pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/
cluster/agent_ssh.sh run 'md5sum /pfs/work9/workspace/scratch/st_ac147838-emri2/t1m2_p2_h0p67_<DATE>/t1_m2_p2_inject.sbatch'
```

- In both `sbatch` lines, replace `cluster/t1_m2_p2_inject.sbatch` at the end by
  `$R/t1_m2_p2_inject.sbatch`. The script sets the workspace itself and still refuses unless the
  `darksiren_emri` tree is `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d` with dirty count 0.
- In step 5, HEAD must read `d9e501790fdc2f451664d6c3027f0ed774d35ab8`.
