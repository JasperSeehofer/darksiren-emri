#!/usr/bin/env bash
# cluster/t1_m2_p2_inject.sbatch -- T-1 small test pool (P2): 20 unsealed tasks at h = 0.67.
#
# A copy of cluster/inject.sbatch (mission M336, round 1). Rules: ERRATUM_m2_R27_R28.md E-5 and
# ERRATUM_m2_20261215.md X7. Submitted only as P2_SHEET.md says. h = 0.67 is public.
#
# Changes against cluster/inject.sbatch, complete list:
#   (1) H_VALUE=0.67 is fixed here; a different H_VALUE in the environment is refused.
#   (2) BASE_SEED, INJ_STEPS and INJ_MIXTURE (0 or 1, required) come from P2_PARAMS.env through
#       `sbatch --export=`; P2_DATE (YYYYMMDD) names the output folder. Never guessed here.
#   (3) Freeze guard: refuses unless HEAD:darksiren_emri is the registered tree and its dirty
#       count is 0. The script never moves the checkout.
#   (4) The workspace is emri2 whatever cluster/cluster.env says; refused if it does not resolve.
#   (5) Job name t1m2-p2; array index 0-19 only (a seed outside the paired tasks is refused).
#   (6) Output goes to $WORKSPACE/t1m2_p2_h0p67_<P2_DATE>/, never to $WORKSPACE/injection_pool_*.
#       RUN_DIR is derived here, not passed. An existing output file of the same task is refused.
#   (7) One record file per task: node, GPU model, HEAD, tree, versions, seed.
# Unchanged: partition, GPU request, time limit, module and venv set-up, the per-task seed rule
# (BASE_SEED + SLURM_ARRAY_TASK_ID), the private working folder, the python command line.
#
# Note: --output and --error are NOT set here; the sheet passes them on the command line so that
# %A and %a are expanded correctly.

#SBATCH --job-name=t1m2-p2
#SBATCH --partition=gpu_a100_short
#SBATCH --gres=gpu:1
#SBATCH --time=00:30:00
#SBATCH --ntasks=1

set -euo pipefail

# ---------------------------------------------------------------------------
# Environment setup
# ---------------------------------------------------------------------------

# SLURM copies sbatch scripts to /var/spool/slurmd/ before execution, so
# BASH_SOURCE[0] points to the spool copy. Use PROJECT_ROOT (exported by
# submit_injection.sh via --export=ALL) or fall back to ~/darksiren-emri.
PROJECT_ROOT="${PROJECT_ROOT:-$HOME/darksiren-emri}"
source "$PROJECT_ROOT/cluster/modules.sh"
# (4) emri2, resolved here: modules.sh of older commits hard-codes the expired workspace `emri`.
WORKSPACE="$(ws_find emri2 2>/dev/null || true)"
export WORKSPACE
source "$VENV_PATH/bin/activate"

# ---------------------------------------------------------------------------
# Validate required environment variables
# ---------------------------------------------------------------------------

if [[ -z "${WORKSPACE:-}" || "$WORKSPACE" != *-emri2 || ! -d "$WORKSPACE" ]]; then
    echo "ERROR: workspace emri2 did not resolve (got '${WORKSPACE:-}')." >&2
    exit 1
fi

if [[ ! "${P2_DATE:-}" =~ ^20[0-9]{6}$ ]]; then
    echo "ERROR: P2_DATE must be YYYYMMDD (got '${P2_DATE:-}')." >&2
    exit 1
fi

if [[ ! "${BASE_SEED:-}" =~ ^[0-9]+$ ]]; then
    echo "ERROR: BASE_SEED is not set to an integer (P2_PARAMS.env)." >&2
    exit 1
fi

if [[ ! "${INJ_STEPS:-}" =~ ^[0-9]+$ ]]; then
    echo "ERROR: INJ_STEPS is not set to an integer (P2_PARAMS.env)." >&2
    exit 1
fi

if [[ ! "${INJ_MIXTURE:-}" =~ ^[01]$ ]]; then
    echo "ERROR: INJ_MIXTURE must be 0 or 1 (P2_PARAMS.env)." >&2
    exit 1
fi

if [[ -n "${H_VALUE:-}" && "$H_VALUE" != "0.67" ]]; then
    echo "ERROR: H_VALUE is fixed to 0.67 in this script (got another value)." >&2
    exit 1
fi
H_VALUE=0.67

if [[ ! "${SLURM_ARRAY_TASK_ID:-}" =~ ^(1?[0-9])$ ]]; then
    echo "ERROR: array index must be 0-19 (got '${SLURM_ARRAY_TASK_ID:-}')." >&2
    exit 1
fi

# ---------------------------------------------------------------------------
# Freeze guard (erratum E-4; CONVENTIONS C-26)
# ---------------------------------------------------------------------------

FREEZE_TREE=71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
HEAD_COMMIT=$(git -C "$PROJECT_ROOT" rev-parse HEAD)
HEAD_TREE=$(git -C "$PROJECT_ROOT" rev-parse HEAD:darksiren_emri)
# Assignments, not substitutions inside a test: a failing git command stops the job here.
PORCELAIN=$(git -C "$PROJECT_ROOT" status --porcelain -- darksiren_emri)
DIRTY=$(printf '%s' "$PORCELAIN" | grep -c '' || true)
if [[ "$HEAD_TREE" != "$FREEZE_TREE" || "$DIRTY" != "0" ]]; then
    echo "STOP: darksiren_emri tree $HEAD_TREE (want $FREEZE_TREE), dirty count $DIRTY (want 0)." >&2
    exit 1
fi

RUN_DIR="$WORKSPACE/t1m2_p2_h0p67_${P2_DATE}"
OUT_CSV="$RUN_DIR/simulations/injections/injection_h_0p67_task_${SLURM_ARRAY_TASK_ID}.csv"
if [[ -e "$OUT_CSV" ]]; then
    echo "STOP: $OUT_CSV exists; a task is never overwritten." >&2
    exit 1
fi

# ---------------------------------------------------------------------------
# Compute per-task seed
# Per-task seed = BASE_SEED + SLURM_ARRAY_TASK_ID
# ---------------------------------------------------------------------------

TASK_SEED=$((BASE_SEED + SLURM_ARRAY_TASK_ID))

# ---------------------------------------------------------------------------
# Run injection campaign
# ---------------------------------------------------------------------------

echo "=== EMRI Injection Campaign ==="
echo "  Array Task ID: $SLURM_ARRAY_TASK_ID"
echo "  H Value:       $H_VALUE"
echo "  Task Seed:     $TASK_SEED (BASE_SEED=$BASE_SEED + $SLURM_ARRAY_TASK_ID)"
echo "  Inj Steps:     $INJ_STEPS"
echo "  Run Dir:       $RUN_DIR"
echo "  Node:          $(hostname)"
echo "  GPU:           ${CUDA_VISIBLE_DEVICES:-not set}"
echo ""

# Injection code uses relative paths from CWD and reads the galaxy catalog via
# ./darksiren_emri/galaxy_catalogue/ (handler.py:24). Use a PRIVATE per-run
# CWD (TC-03) instead of re-pointing the shared $PROJECT_ROOT/simulations
# symlink, so concurrent runs with different RUN_DIRs cannot cross-contaminate.
mkdir -p "$RUN_DIR/simulations/injections"
JOB_CWD="$RUN_DIR/cwd"
mkdir -p "$JOB_CWD"
ln -sfn "$RUN_DIR/simulations" "$JOB_CWD/simulations"
ln -sfn "$PROJECT_ROOT/darksiren_emri" "$JOB_CWD/darksiren_emri"
cd "$JOB_CWD"

# Issue #51: INJ_MIXTURE=1 enables the stratified mix3_50_25_25 measure
# (--injection_mixture; default OFF preserves the pure population draw).
MIXTURE_FLAG=()
if [[ "${INJ_MIXTURE:-0}" == "1" ]]; then
    MIXTURE_FLAG=(--injection_mixture)
fi

# (7) one record per task
mkdir -p "$RUN_DIR/records"
{
    echo "job: ${SLURM_ARRAY_JOB_ID:-none}_${SLURM_ARRAY_TASK_ID}"
    echo "start: $(date -Iseconds)"
    echo "node: $(hostname)"
    echo "partition: ${SLURM_JOB_PARTITION:-unknown}"
    echo "gpu: $(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null || echo unknown)"
    echo "head: $HEAD_COMMIT"
    echo "tree: $HEAD_TREE"
    echo "dirty_count: $DIRTY"
    echo "h_value: $H_VALUE"
    echo "base_seed: $BASE_SEED"
    echo "task_seed: $TASK_SEED"
    echo "inj_steps: $INJ_STEPS"
    echo "inj_mixture: $INJ_MIXTURE"
    python -c 'import sys
from importlib.metadata import distributions
print("python:", sys.version.split()[0])
for d in sorted(distributions(), key=lambda d: str(d.metadata["Name"]).lower()):
    n = str(d.metadata["Name"]).lower()
    if n.startswith(("numpy", "scipy", "pandas", "cupy", "fastemriwaveforms", "emcee")):
        print(f"{n}: {d.version}")'
} > "$RUN_DIR/records/record_task_${SLURM_ARRAY_TASK_ID}.txt"

python -m darksiren_emri "$RUN_DIR" \
    --injection_campaign \
    --h_value "$H_VALUE" \
    --simulation_steps "$INJ_STEPS" \
    --simulation_index "$SLURM_ARRAY_TASK_ID" \
    --seed "$TASK_SEED" \
    --use_gpu \
    ${MIXTURE_FLAG[@]+"${MIXTURE_FLAG[@]}"} \
    --log_level INFO

echo ""
echo "=== Task $SLURM_ARRAY_TASK_ID completed (h=$H_VALUE, seed=$TASK_SEED) ==="
