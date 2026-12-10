"""Rank-1 round 3, item 1: the cause of the regularity gap (mission M320).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md` (A3 §3, §6):

* T0 — the zero-mean-score check at K = 128 (registered, never decisive) on A2's stored scores
  and on T1's altered sets;
* T1 — the sigma_dL link: A2's 128 sets regenerated with each event's distance error replaced by
  the absolute sigma_dL of a uniformly drawn table row (generator 192600 + k), so it no longer
  depends on the event's distance; g_cut, Delta g = g_cut - g and their paired bootstrap s.e.;
* T2 — the numerics: A2's sets 1-32 with every finite-difference step halved (``budget.STEP``
  overridden in-process and restored); Delta_H and Delta_O.

Diagnostics on altered draws or steps, not physics changes; no reported number is read from them.
Every number is provisional (C-10). Imports budget.py, expected_fisher.py and a2_settle.py
unchanged; nothing under darksiren_emri/ changes (R24, C-26).

usage (from the worktree root):
  python -m analysis.rank1.gap_cause t1 --out results/rank1_r3_20261210/gap_cause/t1
  python -m analysis.rank1.gap_cause t2 --out results/rank1_r3_20261210/gap_cause/t2
  python -m analysis.rank1.gap_cause report --dir results/rank1_r3_20261210/gap_cause
"""

import argparse
import json
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

from analysis.rank1 import a2_settle as a2
from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef

Arr = npt.NDArray[np.float64]

TABLE = "seed61000"
CHANNEL = "GLADE+ today"
K_T1 = 128
K_T2 = 32
K_A1 = 16
SEED_SIG = 192600
R2_DIR = Path("results/rank1_r2_20261210")
A3_FILE = ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md"


# --------------------------------------------------------------------------- T1 draws
def draw_events_unlinked(
    cal: ef.Calib,
    n_target: int,
    rng: np.random.Generator,
    sig_tab: Arr,
    rng_sig: np.random.Generator,
    nz: int = ef.NZ_POP_R2,
) -> b.Events:
    """``expected_fisher.draw_events`` with its calls on ``rng`` repeated in number and order;
    the one change: sigma_dL = the absolute sigma_dL of a table row drawn by ``rng_sig``."""
    ev = ef.draw_events(cal, n_target, rng, nz=nz)  # identical calls, including the c draw
    row = rng_sig.integers(0, len(sig_tab), n_target)
    ev.sig_dL = np.asarray(sig_tab[row], dtype=float)
    return ev


def run_set_unlinked(
    cal: ef.Calib, seed: int, k: int, sig_tab: Arr, channels: list[str]
) -> dict[str, Any]:
    """``expected_fisher.run_set`` with ``draw_events_unlinked`` (same SeedSequence spawn)."""
    ss = np.random.SeedSequence(seed)
    r_draw, r_noise, *r_comb = (np.random.default_rng(s) for s in ss.spawn(2 + 3))
    ev = draw_events_unlinked(
        cal, cal.n_table, r_draw, sig_tab, np.random.default_rng(SEED_SIG + k)
    )
    dhat = ev.dL + ev.sig_dL * r_noise.standard_normal(ev.n)
    zg = ef.event_zgrid_r2(ev, cal.zmax)
    scens = b.make_scenarios(b._COSMO_FID)
    out: dict[str, Any] = {
        "z": ev.z,
        "census": {},
        "share_sig_gt_dL": float(np.mean(ev.sig_dL > ev.dL)),
    }
    for ch in channels:
        isc = [s.name for s in scens].index(ch)
        sc = scens[isc]
        C, spec, census = b.build_comb(ev, zg, sc, b._COSMO_FID, r_comb[isc], cal.zmax)
        out["census"][ch] = census
        m = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, sc)
        out[ch] = ef.derivatives(m, zg, C, spec, dhat)
    return out


# --------------------------------------------------------------------------- T2 steps
@contextmanager
def halved_steps() -> Iterator[None]:
    """Halve every entry of ``budget.STEP`` in-process; restore it afterwards."""
    saved = dict(b.STEP)
    try:
        for k in b.STEP:
            b.STEP[k] = saved[k] / 2.0
        yield
    finally:
        b.STEP.clear()
        b.STEP.update(saved)


# --------------------------------------------------------------------------- statistics
def mean_score_z(scores: Arr) -> list[float]:
    """T0: (K, N, >=5) per-event scores -> mean / (s.d./sqrt(K N)) for h, kappa, s, a, sig_rel."""
    x = scores[:, :, :5].reshape(-1, 5)
    return [float(v) for v in x.mean(axis=0) / (x.std(axis=0, ddof=1) / np.sqrt(len(x)))]


def boot_se_dg(
    Fo_a: Arr, Fh_a: Arr, Fo_b: Arr, Fh_b: Arr, seed: int = ef.SEED_BOOT, n_boot: int = 1000
) -> float:
    """Paired bootstrap of Delta g = g_b - g_a: one index vector per resample, both runs."""
    rng = np.random.default_rng(seed)
    K = len(Fo_a)
    vals = []
    for _ in range(n_boot):
        i = rng.integers(0, K, K)
        ga = a2.gap(Fo_a[i].mean(axis=0), Fh_a[i].mean(axis=0))[2]
        gb = a2.gap(Fo_b[i].mean(axis=0), Fh_b[i].mean(axis=0))[2]
        vals.append(gb - ga)
    return float(np.nanstd(vals))


def read_t1(dg: float, se_dg: float, g_cut: float, se_cut: float) -> str:
    """A3 §3 T1 reading, first match wins."""
    if dg > 2 * se_dg and abs(g_cut) <= 2 * se_cut:
        return "link"
    if dg + 2 * se_dg < 0.04:
        return "not the link"
    return "unresolved"


def read_t2(d_h: float, d_o: float) -> str:
    """A3 §3 T2 reading, first match wins."""
    if abs(d_o) >= 0.02:
        return "stop"
    if abs(d_h) >= 0.04:
        return "numerics"
    return "not the numerics"


def letters(t1: str, t2: str, defect: bool) -> str:
    """A3 §3 outcome letters: S overrides; else L and/or N; else P. 'not tested' is neither."""
    if defect or t2 == "stop":
        return "S"
    out = ("L" if t1 == "link" else "") + ("N" if t2 == "numerics" else "")
    return out or "P"


# --------------------------------------------------------------------------- commands
def _meta(out: Path, repo: Path, extra: dict[str, Any]) -> dict[str, Any]:
    return ef.write_meta(
        out,
        repo,
        {"registration_A3": A3_FILE, "module_files_gap_cause": __file__, **extra},
    )


def cmd_t1(args: argparse.Namespace) -> int:
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = ef.calibrate(args.repo, TABLE)
    sig_tab = b.load_events(args.repo, TABLE, b._COSMO_FID).sig_dL
    seeds = [ef.SEED_BLOCK[TABLE] + k for k in range(K_T1)]
    meta = _meta(
        args.out,
        args.repo,
        {
            "table": TABLE,
            "seeds": seeds,
            "sig_seeds": [SEED_SIG, SEED_SIG + K_T1 - 1],
            **ef.calib_dict(cal),
        },
    )
    sets, share = [], []
    t0 = time.time()
    for k, sd in enumerate(seeds):
        s = run_set_unlinked(cal, sd, k, sig_tab, [CHANNEL])
        share.append(s["share_sig_gt_dL"])
        sets.append(s)
        if (k + 1) % 16 == 0:
            print(f"[t1] {k + 1}/{K_T1} sets, {time.time() - t0:.0f} s", flush=True)
    ef.save_sets(args.out / "sets.npz", sets, [CHANNEL])
    meta["share_sig_gt_dL_per_set"] = share
    meta["wall_s"] = time.time() - t0
    meta["ru_maxrss_kb"] = ef.mem_guard("t1 end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def cmd_t2(args: argparse.Namespace) -> int:
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = ef.calibrate(args.repo, TABLE)
    seeds = [ef.SEED_BLOCK[TABLE] + k for k in range(K_T2)]
    meta = _meta(
        args.out,
        args.repo,
        {"table": TABLE, "seeds": seeds, "steps_halved": True, **ef.calib_dict(cal)},
    )
    t0 = time.time()
    std_sets = [ef.run_set(cal, sd, cal.n_table, [CHANNEL]) for sd in seeds[:K_A1]]
    print(f"[t2] standard-step sets 1-{K_A1} regenerated, {time.time() - t0:.0f} s", flush=True)
    with halved_steps():
        meta["steps_used"] = dict(b.STEP)
        half_sets = []
        for k, sd in enumerate(seeds):
            half_sets.append(ef.run_set(cal, sd, cal.n_table, [CHANNEL]))
            if (k + 1) % 8 == 0:
                print(f"[t2] halved {k + 1}/{K_T2}, {time.time() - t0:.0f} s", flush=True)
    meta["steps_restored"] = dict(b.STEP)
    ef.save_sets(args.out / "sets_std_1_16.npz", std_sets, [CHANNEL])
    ef.save_sets(args.out / "sets_half.npz", half_sets, [CHANNEL])
    meta["wall_s"] = time.time() - t0
    meta["ru_maxrss_kb"] = ef.mem_guard("t2 end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def _f(x: float) -> str:
    return f"{x:+.4f}"


def cmd_report(args: argparse.Namespace) -> int:
    d: Path = args.dir
    repo: Path = args.repo
    a2s = {
        t: np.load(repo / R2_DIR / "a2_settle" / f"run_{t}" / "sets.npz")
        for t in ("seed61000", "seed62000")
    }
    a1 = np.load(repo / R2_DIR / f"run_{TABLE}" / "sets.npz")
    a1_ch = json.loads((repo / R2_DIR / f"run_{TABLE}" / "run_metadata.json").read_text())[
        "channels"
    ]
    j = a1_ch.index(CHANNEL)
    res: dict[str, Any] = {"registration": A3_FILE}
    # T0 (i): A2's stored scores
    res["T0_A2"] = {t: mean_score_z(a2s[t]["scores_0"]) for t in a2s}
    A = a2s[TABLE]
    Fo_A, Fh_A = a2.opg_sets(A["scores_0"]), A["FH_0"]
    ro_A, rh_A, g_A = a2.gap(Fo_A.mean(axis=0), Fh_A.mean(axis=0))
    res["A2"] = {"R_OPG": ro_A, "R_H": rh_A, "g": g_A, "g_se": a2.boot_se_g(Fo_A, Fh_A)}
    # T1
    t1p = d / "t1" / "sets.npz"
    if t1p.exists():
        T1 = np.load(t1p)
        m1 = json.loads((d / "t1" / "run_metadata.json").read_text())
        same_z = bool(np.array_equal(T1["z"], A["z"]))
        Fo_c, Fh_c = a2.opg_sets(T1["scores_0"]), T1["FH_0"]
        ro_c, rh_c, g_c = a2.gap(Fo_c.mean(axis=0), Fh_c.mean(axis=0))
        se_c = a2.boot_se_g(Fo_c, Fh_c)
        dg = g_c - g_A
        se_dg = boot_se_dg(Fo_A, Fh_A, Fo_c, Fh_c)
        res["T1"] = {
            "z_identical_to_A2": same_z,
            "R_OPG": ro_c,
            "R_H": rh_c,
            "g_cut": g_c,
            "g_cut_se": se_c,
            "dg": dg,
            "dg_se": se_dg,
            "share_sig_gt_dL": float(np.mean(m1["share_sig_gt_dL_per_set"])),
            "reading": read_t1(dg, se_dg, g_c, se_c) if same_z else "stop (regeneration defect)",
        }
        res["T0_T1"] = mean_score_z(T1["scores_0"])
    else:
        res["T1"] = {"reading": "not tested"}
    # T2
    t2p = d / "t2" / "sets_half.npz"
    if t2p.exists():
        H2 = np.load(t2p)
        S2 = np.load(d / "t2" / "sets_std_1_16.npz")
        same = bool(
            np.array_equal(S2["scores_0"], a1[f"scores_{j}"])
            and np.array_equal(S2["FH_0"], a1[f"FH_{j}"])
        )
        Fo_s, Fh_s = Fo_A[:K_T2], Fh_A[:K_T2]
        Fo_h, Fh_h = a2.opg_sets(H2["scores_0"]), H2["FH_0"]
        ro_s, rh_s, _ = a2.gap(Fo_s.mean(axis=0), Fh_s.mean(axis=0))
        ro_h, rh_h, _ = a2.gap(Fo_h.mean(axis=0), Fh_h.mean(axis=0))
        d_h, d_o = rh_h / rh_s - 1, ro_h / ro_s - 1
        res["T2"] = {
            "sets_1_16_identical_to_A1": same,
            "R_OPG_std": ro_s,
            "R_H_std": rh_s,
            "R_OPG_half": ro_h,
            "R_H_half": rh_h,
            "Delta_H": d_h,
            "Delta_O": d_o,
            "reading": read_t2(d_h, d_o) if same else "stop (regeneration defect)",
        }
    else:
        res["T2"] = {"reading": "not tested"}
    defect = res["T1"]["reading"].startswith("stop (") or res["T2"]["reading"].startswith("stop (")
    res["letter"] = letters(res["T1"]["reading"], res["T2"]["reading"].split(" (")[0], defect)
    (d / "GAP_CAUSE.json").write_text(json.dumps(res, indent=2, default=float))
    print(json.dumps(res, indent=2, default=float))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("t1", "t2"):
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, required=True)
        p.add_argument("--repo", type=Path, default=Path("."))
    q = sub.add_parser("report")
    q.add_argument("--dir", type=Path, required=True)
    q.add_argument("--repo", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    return {"t1": cmd_t1, "t2": cmd_t2, "report": cmd_report}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
