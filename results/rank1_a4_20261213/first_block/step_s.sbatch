#!/usr/bin/env bash
# M329 Step S — the short first job of amendment A4 (§6).
# Registration: .planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md
#   (md5 1d84224a5a52ad8393bfedacce247e5d), §3, §5, §6.
#
# RUN FOLDER (this script's home; copy it here UNCHANGED, then submit FROM here):
#   $WORKSPACE/rank1_a4_20261213/first_block/
# Submit (cluster runner, after gate A4):
#   cd "$WORKSPACE/rank1_a4_20261213/first_block" && sbatch step_s.sbatch
# SLURM's own output files land beside this script (relative --output), never in --out.
# --out = $WORKSPACE/rank1_a4_20261213/first_block/headline_seed61000  (must NOT exist)
#
# The command (A4 §6 = §3's command with --wall_min 1 and the first_block folder):
#   python -m analysis.rank1.joint_likelihood headline --table seed61000 --exact_C --wall_min 1 --out <A4 folder>/first_block/headline_seed61000
# Code: commit a6160929 (trees analysis/rank1 = 62866ada…, darksiren_emri = 71acb98b…).
# Partition cpu_il (CPU, not dev_*; the same partition as Step L). One core, one thread.

#SBATCH --job-name=m329-step-s
#SBATCH --partition=cpu_il
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2000M
#SBATCH --time=01:30:00
#SBATCH --output=step_s-%j.out
#SBATCH --error=step_s-%j.err

set -euo pipefail

STEP="step_s"
WALL_MIN="1"
A4_DATE="20261213"
SUB="first_block"
EXP_HEAD="a6160929"
EXP_TREE_RANK1="62866ada6e90619eaa171eef962ed51f80ed0135"
EXP_TREE_PKG="71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d"

export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

PROJECT_ROOT="$HOME/darksiren-emri"
export PROJECT_ROOT
set +u
source "$PROJECT_ROOT/cluster/modules.sh"
source "$VENV_PATH/bin/activate"
set -u
: "${WORKSPACE:?workspace not resolved by cluster/modules.sh}"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1

RUN_DIR="$WORKSPACE/rank1_a4_${A4_DATE}/${SUB}"
OUT="$RUN_DIR/headline_seed61000"
REC="$RUN_DIR/${STEP}_record_${SLURM_JOB_ID:-nojob}.txt"

# --- guards: run folder, fresh --out, code ------------------------------------
if [[ "$(cd "${SLURM_SUBMIT_DIR:-.}" && pwd -P)" != "$(cd "$RUN_DIR" && pwd -P)" ]]; then
    echo "STOP: submitted from '${SLURM_SUBMIT_DIR:-?}', not from the run folder $RUN_DIR" >&2; exit 2
fi
if [[ -e "$OUT" ]]; then
    echo "STOP: --out exists already: $OUT (A4 §5: a fresh folder only)" >&2; exit 3
fi
cd "$PROJECT_ROOT"
HEAD_FULL="$(git rev-parse HEAD)"
T_RANK1="$(git rev-parse HEAD:analysis/rank1)"
T_PKG="$(git rev-parse HEAD:darksiren_emri)"
DIRTY_AT="$(git status --porcelain -- analysis darksiren_emri_test | wc -l | tr -d ' ')"
if [[ "$HEAD_FULL" != ${EXP_HEAD}* || "$T_RANK1" != "$EXP_TREE_RANK1" || "$T_PKG" != "$EXP_TREE_PKG" || "$DIRTY_AT" != "0" ]]; then
    echo "STOP: checkout is not A4's code: HEAD $HEAD_FULL, analysis/rank1 $T_RANK1, darksiren_emri $T_PKG, dirty(analysis,tests) $DIRTY_AT" >&2; exit 4
fi

# --- record: node, processor, versions (A4 §3) --------------------------------
{
    echo "step: $STEP"
    echo "start_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    echo "job_id: ${SLURM_JOB_ID:-none}"
    echo "partition: ${SLURM_JOB_PARTITION:-?}"
    echo "node: $(hostname)"
    echo "cpu_model: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | sed 's/^ *//')"
    echo "cpus_allowed: $(grep Cpus_allowed_list /proc/self/status | awk '{print $2}')"
    echo "git_head: $HEAD_FULL"
    echo "tree_analysis_rank1: $T_RANK1"
    echo "tree_darksiren_emri: $T_PKG"
    echo "dirty_analysis_tests: $DIRTY_AT"
    echo "dirty_total: $(git status --porcelain | wc -l | tr -d ' ')"
    echo "threads: OMP=$OMP_NUM_THREADS MKL=$MKL_NUM_THREADS OPENBLAS=$OPENBLAS_NUM_THREADS"
    echo "python_exe: $(command -v python)"
    python -c 'import sys, numpy, scipy, emcee; print("python:", sys.version.replace("\n", " ")); print("numpy:", numpy.__version__); print("scipy:", scipy.__version__); print("emcee:", emcee.__version__)'
    echo "--- numpy.show_config ---"
    python -c 'import numpy; numpy.show_config()' 2>&1 || true
    echo "--- threadpoolctl ---"
    python -c 'import threadpoolctl, json; print(json.dumps(threadpoolctl.threadpool_info(), indent=1))' 2>&1 || echo "threadpoolctl not available"
    echo "--- lscpu ---"
    lscpu 2>&1 || true
} > "$REC"

source "$PROJECT_ROOT/cluster/write_provenance.sh"
write_provenance "$RUN_DIR" "M329 A4 $STEP wall_min=$WALL_MIN out=$OUT"

# --- the command (A4 §6) ------------------------------------------------------
TIMER=()
if [[ -x /usr/bin/time ]]; then TIMER=(/usr/bin/time -v -o "$RUN_DIR/${STEP}_time-v_${SLURM_JOB_ID:-nojob}.txt"); fi
set +e
${TIMER[@]+"${TIMER[@]}"} python -m analysis.rank1.joint_likelihood headline --table seed61000 --exact_C --wall_min "$WALL_MIN" --out "$OUT"
RC=$?
set -e

{
    echo "end_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    echo "exit_code: $RC"
} >> "$REC"
if [[ -d "$OUT" ]]; then
    (cd "$OUT" && md5sum -- * > "$RUN_DIR/${STEP}_md5_${SLURM_JOB_ID:-nojob}.txt") || true
fi
exit "$RC"
