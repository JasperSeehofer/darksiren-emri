"""P2 pairing and invariance gate for the T-1 small test pool (erratum E-5, mission M336).

Implements rule block E-5 of ``ERRATUM_m2_R27_R28.md``, with P2-0's column list as the author ruled
it on 2026-12-15 19:42 (``ERRATUM_m2_20261215_pairing.md``, block X8). Two checks, in this order:

P2-0, pairing
    Small-pool rows (h = 0.67) are matched to rows of the SAME task of the pool of record
    (h = 0.73) by exact equality of every column both files of the task have, except ``h_inj``,
    ``luminosity_distance``, ``SNR`` and the code stamp ``code_rev``. Columns only one file has
    are listed, not compared. Passes if at least 95 % of the small-pool rows find a match. Below
    that the verdict is ``FAILED (unpaired)`` and the second check is not computed. The gate
    refuses, with no verdict, if the compared columns lack ``z`` or ``M`` or differ between tasks
    (the note's implementation notes: a choice of mission M337, not the author's words).

Invariance
    The production survival grid (60 d_L bins x 40 M bins, ``local_linear``, z-resolved) is built
    by the landed ``SimulationDetectionProbability`` from the matched small-pool rows and,
    separately, from the same matched rows of the pool of record. Passes if
    max |delta p_det| <= 1e-3.

Where E-5 leaves a choice open, the stricter reading is taken, except in the last point:

* "exact equality" is equality of the text in the CSV files, column by column, on the compared
  columns of the pairing note.
* Each row of the pool of record is used at most once; tasks are never mixed.
* Both surfaces that E-5's grid names are compared, and the larger difference counts: the with-mass
  surface at every (d_L, M) centre, and the z-resolved surface at every d_L centre on all 121
  redshift slices of the estimator. No cell is left out for low occupancy. Production also reads
  the z-resolved surface per sky band; E-5 does not name it, so it is reported as a diagnostic.
* The two sides are compared at the same physical points, the d_L centres of BOTH grids. (The
  grids size themselves from their own rows; comparing cell number with cell number would hide a
  common rescaling of all distances.)
* Not the strictest possible: the surfaces are compared at those d_L bin centres only, as E-5's
  "60 d_L bins" names them. A row whose horizon (SNR x d_L) moves but stays between two centres
  changes no compared point, so the verdict can be PASS. Read the diagnostic
  ``max_rel_diff_SNR_times_dL`` beside the verdict: it shows such a shift.

Every file of the pool of record is first checked against ``POOL_MANIFEST.md5``; a difference is a
refusal, not a verdict. The script reads only the two folders and the manifest, all at public h.

``match_fraction_e5_literal`` in the output is a diagnostic, NOT verdict-bearing: the fraction under
E-5 as worded (every column except its three; a column on one side only counts as unequal).

Usage::

    python scripts/sealed_mock/p2_pairing_gate.py --small <dir> --record <dir> --out <file.json>
    python scripts/sealed_mock/p2_pairing_gate.py --pilot --small <dir> --record <dir> --out ...

Exit codes: 0 PASS, 1 FAIL, 2 refused, 3 FAILED (unpaired).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
import pandas as pd

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from darksiren_emri.bayesian_inference.simulation_detection_probability import (  # noqa: E402
    SimulationDetectionProbability,
)
from darksiren_emri.constants import SNR_THRESHOLD  # noqa: E402

# Registered values (E-1, E-4, E-5).
K_TASKS = 20
H_SMALL, H_RECORD = 0.67, 0.73
EXCLUDED_COLUMNS = ("h_inj", "luminosity_distance", "SNR")
CODE_STAMP_COLUMN = "code_rev"
PAIRING_NOTE = "ERRATUM_m2_20261215_pairing.md"
MIN_MATCH_FRACTION = 0.95
MAX_ABS_DELTA_PDET = 1e-3
DL_BINS, MASS_BINS, ESTIMATOR = 60, 40, "local_linear"
Z_SLICES = 121  # the estimator's own redshift nodes, uniform in ln(1+z) from 0 to the pool maximum
MANIFEST_MD5 = "75f4030d5d3b0405fd948049bef5767e"
FREEZE_TREE = "71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d"
DEFAULT_MANIFEST = (
    REPO / "results/campaign51_20260728/realistic_20260729/graph1_20260901/exec"
    "/r-timeout-selection/POOL_MANIFEST.md5"
)

PASS, FAIL, UNPAIRED = "PASS", "FAIL", "FAILED (unpaired)"
PILOT_PASS, PILOT_FAIL = "PILOT PASS (P2-0 on one task)", "PILOT FAIL (P2-0 on one task)"
EXIT_CODES = {PASS: 0, PILOT_PASS: 0, FAIL: 1, UNPAIRED: 3, PILOT_FAIL: 3}

FloatArray = npt.NDArray[np.float64]


class GateError(RuntimeError):
    """An input does not satisfy a precondition: the gate refuses and gives no verdict."""


@dataclass
class Pairing:
    """Result of P2-0: the matched rows of each task, in the small pool's row order."""

    small: dict[int, pd.DataFrame]
    record: dict[int, pd.DataFrame]
    n_small: int
    n_record: int
    n_matched: int
    columns: tuple[str, ...] = ()  # the compared columns (empty for the literal E-5 diagnostic)

    @property
    def fraction(self) -> float:
        return self.n_matched / self.n_small


def file_md5(path: Path) -> str:
    return hashlib.md5(path.read_bytes(), usedforsecurity=False).hexdigest()


def task_file(h: float, task: int) -> str:
    return f"injection_h_{str(h).replace('.', 'p')}_task_{task}.csv"


def list_md5(folder: Path) -> str:
    """E-1's content-manifest fingerprint: ``ls -1 *.csv | sort | xargs md5sum | md5sum``.

    ``sort`` depends on the locale. ``POOL_MANIFEST.md5`` has the ``en_US.UTF-8`` order, which
    ignores punctuation (``task_10.csv`` precedes ``task_1.csv``). That order is reproduced here, so
    the value does not depend on this host's locale.
    """
    names = sorted((p.name for p in folder.glob("*.csv")), key=_collation_key)
    text = "".join(f"{file_md5(folder / n)}  {n}\n" for n in names)
    return hashlib.md5(text.encode(), usedforsecurity=False).hexdigest()


def _collation_key(name: str) -> tuple[str, str]:
    return "".join(c for c in name.lower() if c.isalnum()), name


def check_manifest(
    record_dir: Path, tasks: list[int], manifest: Path, manifest_md5: str = MANIFEST_MD5
) -> None:
    """Refuse unless the manifest is the pinned one and every used record file matches it."""
    got = file_md5(manifest)
    if got != manifest_md5:
        raise GateError(f"manifest md5 {got} != pinned {manifest_md5}")
    lines = (line.split() for line in manifest.read_text().splitlines())
    pins = {parts[1]: parts[0] for parts in lines if len(parts) == 2}
    for task in tasks:
        name = task_file(H_RECORD, task)
        if name not in pins:
            raise GateError(f"{name} is not in the manifest")
        if not (record_dir / name).is_file():
            raise GateError(f"pool-of-record file {name} is missing")
        got = file_md5(record_dir / name)
        if got != pins[name]:
            raise GateError(f"{name}: md5 {got} != manifest {pins[name]}")


def load_tasks(folder: Path, h: float, tasks: list[int]) -> dict[int, pd.DataFrame]:
    """Read the task files as text (no float conversion) and check their ``h_inj`` column."""
    frames: dict[int, pd.DataFrame] = {}
    for task in tasks:
        path = folder / task_file(h, task)
        if not path.is_file():
            raise GateError(f"{path.name} is missing in {folder}")
        frame = pd.read_csv(path, dtype=str, keep_default_na=False)
        absent = [c for c in (*EXCLUDED_COLUMNS, "z", "M", "qS") if c not in frame.columns]
        if absent:
            raise GateError(f"{path.name} lacks columns {absent}")
        if frame.empty:
            raise GateError(f"{path.name} has no rows")
        if not np.all(frame["h_inj"].astype(float) == h):
            raise GateError(f"{path.name} holds rows with h_inj != {h}")
        frames[task] = frame
    return frames


def compared_columns(small_cols: list[str], record_cols: list[str]) -> list[str]:
    """The pairing note's columns (block X8): in both files, minus E-5's three and the code stamp."""
    cols = [
        c
        for c in small_cols
        if c in record_cols and c not in EXCLUDED_COLUMNS and c != CODE_STAMP_COLUMN
    ]
    missing = [c for c in ("z", "M") if c not in cols]
    if missing:
        raise GateError(f"compared columns {cols} lack {missing}; the pairing note refuses")
    return cols


def pair_rows(
    small: dict[int, pd.DataFrame],
    record: dict[int, pd.DataFrame],
    *,
    literal_e5: bool = False,
) -> Pairing:
    """P2-0: match rows task by task on the compared columns of the pairing note.

    ``literal_e5`` is the diagnostic variant: E-5 as worded, every column but its three, and no
    match at all when the two files do not have the same columns.
    """
    small_rows: dict[int, pd.DataFrame] = {}
    record_rows: dict[int, pd.DataFrame] = {}
    n_matched = 0
    first: int | None = None
    reference: list[str] = []
    for task, s in small.items():
        r = record[task]
        if literal_e5:
            cols = [c for c in s.columns if c not in EXCLUDED_COLUMNS]
            comparable = set(cols) == {c for c in r.columns if c not in EXCLUDED_COLUMNS}
        else:
            cols = compared_columns(list(s.columns), list(r.columns))
            comparable = True
            if first is None:
                first, reference = task, cols
            elif set(cols) != set(reference):
                raise GateError(
                    f"compared columns of task {task} {sorted(cols)} differ from those of "
                    f"task {first} {sorted(reference)}"
                )
        s_idx: list[int] = []
        r_idx: list[int] = []
        if comparable:
            free: dict[tuple[str, ...], list[int]] = defaultdict(list)
            for i, key in enumerate(r[cols].itertuples(index=False, name=None)):
                free[key].append(i)
            for i, key in enumerate(s[cols].itertuples(index=False, name=None)):
                if free.get(key):
                    s_idx.append(i)
                    r_idx.append(free[key].pop(0))
        small_rows[task] = s.iloc[s_idx]
        record_rows[task] = r.iloc[r_idx]
        n_matched += len(s_idx)
    return Pairing(
        small_rows,
        record_rows,
        sum(len(f) for f in small.values()),
        sum(len(f) for f in record.values()),
        n_matched,
        tuple(reference),
    )


def build_estimator(
    rows: dict[int, pd.DataFrame], h: float, folder: Path
) -> SimulationDetectionProbability:
    """The landed production estimator on the given rows, written out unchanged as CSV text."""
    folder.mkdir()
    for task, frame in rows.items():
        if not frame.empty:
            frame.to_csv(folder / task_file(h, task), index=False)
    return SimulationDetectionProbability(
        str(folder),
        SNR_THRESHOLD,
        dl_bins=DL_BINS,
        mass_bins=MASS_BINS,
        estimator="local_linear",
        pdet_z_resolved=True,
    )


def _centres(est: SimulationDetectionProbability, h: float) -> tuple[FloatArray, FloatArray]:
    flags = est.quality_flags(h)
    dl_edges = np.asarray(flags["dl_edges"], dtype=np.float64)
    m_edges = np.asarray(flags["M_edges"], dtype=np.float64)
    return 0.5 * (dl_edges[:-1] + dl_edges[1:]), np.sqrt(m_edges[:-1] * m_edges[1:])


def _largest(
    delta: FloatArray, dl: FloatArray, other: FloatArray, other_name: str
) -> dict[str, Any]:
    i, j = np.unravel_index(int(np.argmax(delta)), delta.shape)
    return {
        "max_abs_delta_pdet": float(delta[i, j]),
        "at": {"d_L_Gpc": float(dl[i]), other_name: float(other[j])},
        "n_points": int(delta.size),
        "n_points_above_gate": int(np.count_nonzero(delta > MAX_ABS_DELTA_PDET)),
    }


def compare_surfaces(pairing: Pairing) -> dict[str, Any]:
    """max |delta p_det| over both production surfaces at common physical points."""
    with tempfile.TemporaryDirectory(prefix="m336-gate-") as tmp:
        est_s = build_estimator(pairing.small, H_SMALL, Path(tmp) / "small")
        est_r = build_estimator(pairing.record, H_RECORD, Path(tmp) / "record")
    dl_s, m_s = _centres(est_s, H_SMALL)
    dl_r, m_r = _centres(est_r, H_RECORD)
    dl = np.unique(np.concatenate([dl_s, dl_r]))
    mass = np.unique(np.concatenate([m_s, m_r]))

    frame_r = pd.concat(pairing.record.values(), ignore_index=True)
    in_a = (
        (frame_r["stratum"].isin(["a", ""])).to_numpy()
        if "stratum" in frame_r.columns
        else np.ones(len(frame_r), dtype=np.bool_)
    )
    z_rows = frame_r["z"].astype(float).to_numpy()[in_a]
    z = np.expm1(np.linspace(0.0, float(np.max(np.log1p(z_rows))), Z_SLICES))

    dl_m, m_m = np.meshgrid(dl, mass, indexing="ij")
    dl_z, z_z = np.meshgrid(dl, z, indexing="ij")

    def with_mass(est: SimulationDetectionProbability, h: float) -> FloatArray:
        p = est.detection_probability_with_bh_mass_interpolated(
            dl_m.ravel(), m_m.ravel(), 0.0, 0.0, h=h
        )
        return np.asarray(p, dtype=np.float64).reshape(dl_m.shape)

    def z_resolved(est: SimulationDetectionProbability, h: float) -> FloatArray:
        p = est.detection_probability_without_bh_mass_interpolated_zero_fill(
            dl_z.ravel(), 0.0, 0.0, h=h, z=z_z.ravel()
        )
        return np.asarray(p, dtype=np.float64).reshape(dl_z.shape)

    d_mass = np.abs(with_mass(est_s, H_SMALL) - with_mass(est_r, H_RECORD))
    d_z = np.abs(z_resolved(est_s, H_SMALL) - z_resolved(est_r, H_RECORD))
    d_band = np.abs(
        est_s.survival_per_band(dl_z.ravel(), z=z_z.ravel())
        - est_r.survival_per_band(dl_z.ravel(), z=z_z.ravel())
    )
    if not (np.all(np.isfinite(d_mass)) and np.all(np.isfinite(d_z))):
        raise GateError("a survival surface holds non-finite values")
    surfaces = {
        "with_mass": _largest(d_mass, dl, mass, "M_z_Msun"),
        "z_resolved": _largest(d_z, dl, z, "z"),
    }
    worst = max(surfaces, key=lambda k: float(surfaces[k]["max_abs_delta_pdet"]))

    horizons = []
    for rows in (pairing.small, pairing.record):
        frame = pd.concat(rows.values(), ignore_index=True)
        horizons.append(
            frame["SNR"].astype(float).to_numpy()
            * frame["luminosity_distance"].astype(float).to_numpy()
        )
    with np.errstate(divide="ignore", invalid="ignore"):
        rel = np.abs(horizons[0] - horizons[1]) / np.abs(horizons[1])
    n_a = int(np.count_nonzero(in_a))
    return {
        "max_abs_delta_pdet": surfaces[worst]["max_abs_delta_pdet"],
        "surface": worst,
        "at": surfaces[worst]["at"],
        "surfaces": surfaces,
        "diagnostics_not_verdict_bearing": {
            "n_rows_population_stratum": n_a,
            "one_row_step_unweighted": 1.0 / n_a,
            "max_abs_delta_pdet_per_sky_band": float(np.max(d_band)),
            "max_rel_diff_SNR_times_dL": float(np.nanmax(rel)),
            "median_rel_diff_SNR_times_dL": float(np.nanmedian(rel)),
        },
    }


def run_gate(
    small_dir: Path,
    record_dir: Path,
    manifest: Path = DEFAULT_MANIFEST,
    *,
    manifest_md5: str = MANIFEST_MD5,
    pilot: bool = False,
) -> dict[str, Any]:
    """Run P2-0 and, unless ``pilot`` or unpaired, the invariance gate. Raises GateError."""
    tasks = [0] if pilot else list(range(K_TASKS))
    if not pilot:
        expected = {task_file(H_SMALL, t) for t in tasks}
        found = {p.name for p in small_dir.glob("*.csv")}
        if found != expected:
            raise GateError(
                f"small pool must hold exactly tasks 0-{K_TASKS - 1}: missing "
                f"{sorted(expected - found)}, unexpected {sorted(found - expected)}"
            )
    check_manifest(record_dir, tasks, manifest, manifest_md5)
    small = load_tasks(small_dir, H_SMALL, tasks)
    record = load_tasks(record_dir, H_RECORD, tasks)
    pairing = pair_rows(small, record)
    literal = pair_rows(small, record, literal_e5=True)

    s_cols = {c for f in small.values() for c in f.columns}
    r_cols = {c for f in record.values() for c in f.columns}
    result: dict[str, Any] = {
        "mode": "pilot (P2-0 only, one task)" if pilot else "registered (P2-0, then invariance)",
        "tasks": tasks,
        "rows_small": pairing.n_small,
        "rows_record": pairing.n_record,
        "rows_matched": pairing.n_matched,
        "match_fraction": pairing.fraction,
        "match_fraction_required": MIN_MATCH_FRACTION,
        "pairing_rule": (
            f"{PAIRING_NOTE}, block X8: every column both files of a task have, except h_inj, "
            "luminosity_distance, SNR and code_rev"
        ),
        "compared_columns": list(pairing.columns),
        "excluded_columns": [*EXCLUDED_COLUMNS, CODE_STAMP_COLUMN],
        "columns_only_in_small": sorted(s_cols - r_cols),
        "columns_only_in_record": sorted(r_cols - s_cols),
        "match_fraction_e5_literal": literal.fraction,
        "match_fraction_e5_literal_note": (
            "diagnostic, not verdict-bearing: E-5 as worded, before the author's ruling of "
            "2026-12-15 19:42"
        ),
        "small_pool_list_md5": list_md5(small_dir),
        "max_abs_delta_pdet": None,
        "max_abs_delta_pdet_allowed": MAX_ABS_DELTA_PDET,
    }
    paired = pairing.fraction >= MIN_MATCH_FRACTION
    if pilot:
        result["verdict"] = PILOT_PASS if paired else PILOT_FAIL
    elif not paired:
        result["verdict"] = UNPAIRED
    else:
        result.update(compare_surfaces(pairing))
        ok = result["max_abs_delta_pdet"] <= MAX_ABS_DELTA_PDET
        result["verdict"] = PASS if ok else FAIL
    return result


def _git(*args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True
    )
    return out.stdout.strip()


def provenance() -> dict[str, str]:
    """Code identity; refuses when the estimator is not the frozen one (E-4)."""
    tree = _git("rev-parse", "HEAD:darksiren_emri")
    dirty = _git("status", "--porcelain", "--", "darksiren_emri")
    if tree != FREEZE_TREE or dirty:
        raise GateError(f"darksiren_emri tree {tree} or its working copy is not the frozen one")
    return {
        "head": _git("rev-parse", "HEAD"),
        "darksiren_emri_tree": tree,
        "script_blob": _git("hash-object", str(Path(__file__).resolve())),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--small", type=Path, required=True, help="folder of the h = 0.67 CSVs")
    parser.add_argument("--record", type=Path, required=True, help="folder of the h = 0.73 CSVs")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--out", type=Path, required=True, help="JSON result (never overwritten)")
    parser.add_argument("--pilot", action="store_true", help="P2-0 on task 0 only")
    args = parser.parse_args(argv)
    if args.pilot:
        print("PILOT MODE: P2-0 on task 0 only. This is not the registered gate.")
    try:
        if args.out.exists():
            raise GateError(f"{args.out} exists; the gate is computed once")
        code = provenance()
        result = run_gate(args.small, args.record, args.manifest, pilot=args.pilot)
    except (GateError, OSError, subprocess.CalledProcessError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    text = json.dumps({**result, "code": code}, indent=2)
    args.out.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"VERDICT: {result['verdict']}")
    return EXIT_CODES[result["verdict"]]


if __name__ == "__main__":
    sys.exit(main())
