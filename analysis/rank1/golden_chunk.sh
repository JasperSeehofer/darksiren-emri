#!/usr/bin/env bash
# One chunk of mission M342 under the host rules: golden_chunk.sh OUT LIMIT_S SEED MODULE ARGS...
# At most two chunks at once; starts only with >= 3000 MB available and no land unit active; a chunk
# killed by its limit is re-run once at double the limit and never read as a result. Logs to CLOCK.txt.
set -u
out=$1 limit=$2 seed=$3; shift 3
clock=.planning/missions/M342/CLOCK.txt
py=/home/ops/Repositories/darksiren-emri/.venv/bin/python
lock=${XDG_RUNTIME_DIR:-/tmp}/m342-chunk
mem() { awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo; }
land() { systemctl --user list-units --no-legend --plain 'mission-land-*' | awk '{print $1}' | grep -v '^mission-land-check-'; }
log() { echo "$(date '+%F %T') $*" >> "$clock"; }
[ -e "$out/result.json" ] && { log "chunk $out skipped (present)"; exit 0; }
mkdir -p "$out"
# one of two slots
while :; do
  exec 8>"$lock.slot1"; flock -n 8 && break
  exec 8>"$lock.slot2"; flock -n 8 && break
  sleep 2
done
for attempt in 1 2; do
  exec 9>"$lock.gate"; flock 9
  waited=0
  while [ "$(mem)" -lt 3000 ] || [ -n "$(land)" ] || [ -e "$lock.pause" ]; do
    [ $waited = 0 ] && log "WAIT start ($out; mem $(mem) MB; land '$(land)')"
    waited=1; sleep 10
  done
  [ $waited = 1 ] && log "WAIT end ($out; mem $(mem) MB)"
  log "chunk $out start (attempt $attempt, seed $seed, limit $limit s, mem $(mem) MB, HEAD $(git rev-parse --short HEAD)): $*"
  t0=$(date +%s)
  # shellcheck disable=SC2086
  systemd-run --user --scope --quiet -p MemoryMax=1536M -p MemorySwapMax=0 -p RuntimeMaxSec="$limit" -- \
    nice -n 19 env OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
    /usr/bin/time -v "$py" -m "$@" --out "$out" > "$out/run.log" 2>&1 8>&- 9>&- &
  pid=$!
  sleep 6; flock -u 9
  wait $pid; rc=$?
  t1=$(date +%s)
  log "chunk $out end rc=$rc wall $((t1 - t0)) s peak $(awk '/Maximum resident/ {print $NF}' "$out/run.log") kB"
  [ $rc = 0 ] && exit 0
  if [ $((t1 - t0)) -ge "$limit" ]; then
    log "chunk $out KILLED by its limit; never read as a result"
    limit=$((2 * limit))
  else
    exit $rc
  fi
done
exit 1
