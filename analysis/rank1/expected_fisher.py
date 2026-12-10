"""Rank-1 information budget, round 2: the expected Fisher on model-drawn data (mission M316).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md` (A1):

* F_exp = mean over K model-drawn sets of ``budget.fisher_opg`` (per-event score outer products,
  s = grad ln numerator_i - grad ln alpha), central differences with round 1's steps (A1 item 2);
* F_H = mean over the same sets of ``budget.fisher`` (negative Hessian), the regularity check;
* model draws with distance errors sigma_dL = d_L c / SNR (A1 item 4);
* population and alpha to z_max = 3.0 (4.0 fallback), kappa0 and the horizon re-fitted (item 5);
* alpha on 3,000 nodes uniform in ln(1+z); per-event numerators on round 1's 161-node grids,
  clipped to [1e-3, z_max] (item 7).

Derivation: docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md (C-10: presented /
PENDING-AUTHOR; every number is provisional until the owner approves it).

Imports round 1's ``analysis/rank1/budget.py`` without editing it. Nothing under darksiren_emri/
changes (R24, C-26).

usage:
  python -m analysis.rank1.expected_fisher probe --out DIR
  python -m analysis.rank1.expected_fisher run --table seed61000 --K 16 --out DIR
  python -m analysis.rank1.expected_fisher converge --table seed61000 --K 16 --out DIR
  python -m analysis.rank1.expected_fisher diagnostic --table seed61000 --out DIR
"""

import argparse
import datetime as _dt
import json
import resource
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

from analysis.rank1 import budget as b

Arr = npt.NDArray[np.float64]

ZMAX_R2 = 3.0
ZMAX_FALLBACK = 4.0
PDET_EDGE_TOL = 1e-4
NZ_POP_R2 = 3000
NZ_EVENT_R2 = 161
NM_ALPHA = 121
K_DEFAULT = 16
SEED_BLOCK = {"seed61000": 192200, "seed62000": 192300}
SEED_PROBE = 192299
SEED_BOOT = 192400
SEED_DIAG = 192000  # the diagnostic row is "otherwise as round 1": R = 8, seeds 192000...
P5 = ["h", "kappa", "s", "a", "sig_rel"]
P6 = P5 + ["Om"]
CHANNELS = ["POP", "GLADE+ today", "LSST+Euclid photometry", "pointed spectroscopy (N=20)"]
RSS_STOP_KB = int(1.4 * 1024 * 1024)
DRAW_BATCH = 20000


# --------------------------------------------------------------------------- host guard
def mem_guard(where: str) -> int:
    """Stop the process above 1.4 GB peak RSS (mission host rule); returns ru_maxrss in kB."""
    rss = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if rss > RSS_STOP_KB:
        raise SystemExit(f"STOP: peak RSS {rss} kB > 1.4 GB at {where} (host rule)")
    return rss


# --------------------------------------------------------------------------- grids, alpha
def zgrid_pop(zmax: float, n: int = NZ_POP_R2) -> Arr:
    """Global population grid: n nodes uniform in ln(1+z) on [1e-3, zmax] (A1 item 7)."""
    u = np.linspace(np.log1p(1e-3), np.log1p(zmax), n)
    return np.asarray(np.expm1(u))


def _cosmo(om: float) -> b.Cosmo:
    return b.Cosmo(om) if abs(om - b.FID["Om"]) > 1e-12 else b._COSMO_FID


def alpha_r2(
    par: dict[str, float],
    sel: b.Selection,
    kappa0: float,
    zmax: float,
    nz: int = NZ_POP_R2,
    mass_kink: bool = True,
) -> float:
    """alpha(theta) on the ln(1+z)-uniform grid (trapezoid in z on the mapped nodes)."""
    cosmo = _cosmo(par["Om"])
    zg = zgrid_pop(zmax, nz)
    lm = np.linspace(4.0, 7.0, NM_ALPHA)
    pz = b.ppop(zg, kappa0 + par["kappa"], cosmo, par["h"])
    if mass_kink:
        ph = b.phi_dex(lm, par["s"]) / b.phi_norm(par["s"])
    else:
        ph = 10 ** (par["s"] * (lm - 5.0)) / b._pl_norm(par["s"])
    dl = cosmo.dL(zg, par["h"])
    lnmz = np.log(10 ** lm[None, :] * (1 + zg[:, None]))
    pd = sel.pdet(dl[:, None] * np.ones_like(lnmz), lnmz)
    inner = np.trapezoid(ph[None, :] * pd, lm, axis=1)
    return float(np.trapezoid(pz * inner, zg))


def fit_kappa0_r2(
    ev: b.Events, cosmo: b.Cosmo, zmax: float, nz: int = NZ_POP_R2, n_iter: int = 2
) -> tuple[float, b.Selection]:
    """Round 1's procedure (PREREGISTRATION_RANK1.md section 2.1, budget.fit_kappa0) with alpha
    evaluated on the round-2 grid and z_max."""
    kappa0 = 0.0
    sel = b.fit_selection(ev, cosmo, kappa0)
    grid = np.linspace(-3.0, 5.0, 161)
    base = {**b.FID, "kappa": 0.0}
    for _ in range(n_iter):
        lpd = np.log(sel.pdet(ev.dL, np.log(ev.Mz)) + 1e-300).sum()
        ll = [
            np.log(b.ppop(ev.z, k, cosmo, b.FID["h"])).sum()
            + lpd
            - ev.n * np.log(alpha_r2(base, sel, k, zmax, nz))
            for k in grid
        ]
        kappa0 = float(grid[int(np.argmax(ll))])
        sel = b.fit_selection(ev, cosmo, kappa0)
    return kappa0, sel


# --------------------------------------------------------------------------- calibration
@dataclass
class Calib:
    table: str
    kappa0: float
    sel: b.Selection
    zmax: float
    pdet_edge_3: float  # P_det(d_L(3.0, 0.73), heaviest table M_z) at the z_max = 3 fit
    c_tab: Arr  # SNR_i sigma_dL,i / d_L,i of the table
    aeff_tab: Arr
    snr_tab: Arr
    n_table: int


def calibrate(repo: Path, table: str, nz: int = NZ_POP_R2) -> Calib:
    cosmo = b._COSMO_FID
    ev = b.load_events(repo, table, cosmo)
    lnmz_max = np.array([np.log(ev.Mz.max())])

    def edge(sel: b.Selection) -> float:
        d3 = cosmo.dL(np.array([ZMAX_R2]), b.FID["h"])
        return float(sel.pdet(d3, lnmz_max)[0])

    kappa0, sel = fit_kappa0_r2(ev, cosmo, ZMAX_R2, nz)
    p3 = edge(sel)
    zmax = ZMAX_R2
    if p3 > PDET_EDGE_TOL:
        zmax = ZMAX_FALLBACK
        kappa0, sel = fit_kappa0_r2(ev, cosmo, zmax, nz)
    return Calib(
        table=table,
        kappa0=kappa0,
        sel=sel,
        zmax=zmax,
        pdet_edge_3=p3,
        c_tab=ev.snr * ev.sig_dL / ev.dL,
        aeff_tab=ev.aeff,
        snr_tab=ev.snr,
        n_table=ev.n,
    )


# --------------------------------------------------------------------------- model draws
def _inv_cdf_sampler(x: Arr, pdf: Arr) -> tuple[Arr, Arr]:
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (pdf[1:] + pdf[:-1]) * np.diff(x))])
    return x, cdf / cdf[-1]


def draw_events(
    cal: Calib, n_target: int, rng: np.random.Generator, name: str = "model", nz: int = NZ_POP_R2
) -> b.Events:
    """A1 item 4: one model-drawn set of n_target detected events (true z in ev.z)."""
    cosmo = b._COSMO_FID
    h0 = b.FID["h"]
    zg = zgrid_pop(cal.zmax, nz)
    zx, zc = _inv_cdf_sampler(zg, b.ppop(zg, cal.kappa0, cosmo, h0))
    lm = np.linspace(4.0, 7.0, 3001)
    mx, mc = _inv_cdf_sampler(lm, b.phi_dex(lm, b.FID["s"]))
    keep: dict[str, list[Arr]] = {k: [] for k in ("z", "Mz", "dL", "dhor")}
    n_kept = 0
    while n_kept < n_target:
        z = np.interp(rng.random(DRAW_BATCH), zc, zx)
        logm = np.interp(rng.random(DRAW_BATCH), mc, mx)
        mz = 10**logm * (1 + z)
        dl = cosmo.dL(z, h0)
        lndhor = cal.sel.mu(np.log(mz)) + cal.sel.sig * rng.standard_normal(DRAW_BATCH)
        ok = np.log(dl) < lndhor
        keep["z"].append(z[ok])
        keep["Mz"].append(mz[ok])
        keep["dL"].append(dl[ok])
        keep["dhor"].append(np.exp(lndhor[ok]))
        n_kept += int(ok.sum())
        mem_guard("draw_events")
    arr = {k: np.concatenate(v)[:n_target] for k, v in keep.items()}
    snr = b.SNR_THR * arr["dhor"] / arr["dL"]
    c = cal.c_tab[rng.integers(0, cal.n_table, n_target)]
    sig = arr["dL"] * c / snr
    row = rng.integers(0, cal.n_table, n_target)
    aeff = cal.aeff_tab[row] * (cal.snr_tab[row] / snr) ** 2
    return b.Events(
        name=name, Mz=arr["Mz"], dL=arr["dL"], sig_dL=sig, snr=snr, aeff=aeff, z=arr["z"]
    )


def event_zgrid_r2(ev: b.Events, zmax: float, n: int = NZ_EVENT_R2) -> Arr:
    """Round 1's as-run per-event grid (budget.event_zgrid) with n nodes, clipped to [1e-3, zmax]."""
    gam = b._COSMO_FID.gamma(ev.z)
    sz = (ev.sig_dL / ev.dL) * (1 + ev.z) / gam
    half = 10.0 * sz + 0.01 * ev.z
    lo = np.maximum(ev.z - half, 1e-4)
    hi = ev.z + half
    t = np.linspace(0.0, 1.0, n)
    return np.asarray(np.clip(lo[:, None] + (hi - lo)[:, None] * t[None, :], 1e-3, zmax))


# --------------------------------------------------------------------------- derivatives
def derivatives(
    m: b.Model,
    zg: Arr,
    C: Arr | None,
    spec: npt.NDArray[np.bool_] | None,
    dhat: Arr,
    nz_pop: int = NZ_POP_R2,
    hessian: bool = True,
    grad_params: list[str] = P6,
    hess_params: list[str] = P5,
) -> dict[str, Arr]:
    """Per-event scores (N, len(grad_params)) and, optionally, the summed negative Hessian
    F_H = sum_i H_i - N H_alpha over hess_params (budget.hessian_terms with alpha_r2)."""
    cache: dict[tuple[tuple[str, int], ...], tuple[Arr, float]] = {}

    def f(offs: dict[str, int]) -> tuple[Arr, float]:
        key = tuple(sorted((k, v) for k, v in offs.items() if v != 0))
        if key not in cache:
            par = dict(b.FID)
            for k, o in key:
                par[k] = b.FID[k] + o * b.STEP[k]
            lnn = b.per_event_lnnum(par, m, zg, C, spec, dhat)
            lna = float(np.log(alpha_r2(par, m.sel, m.kappa0, m.zmax, nz_pop, m.mass_kink)))
            cache[key] = (lnn, lna)
            mem_guard("derivatives")
        return cache[key]

    n = m.ev.n
    G = np.zeros((n, len(grad_params)))
    for j, p in enumerate(grad_params):
        fu, au = f({p: 1})
        fd, ad = f({p: -1})
        G[:, j] = (fu - fd) / (2 * b.STEP[p]) - (au - ad) / (2 * b.STEP[p])
    out: dict[str, Arr] = {"scores": G}
    if hessian:
        P = len(hess_params)
        F = np.zeros((P, P))
        f0, a0 = f({})
        for j in range(P):
            pj = hess_params[j]
            for k in range(j, P):
                pk = hess_params[k]
                if j == k:
                    fu, au = f({pj: 1})
                    fd, ad = f({pj: -1})
                    d2 = (fu - 2 * f0 + fd) / b.STEP[pj] ** 2
                    d2a = (au - 2 * a0 + ad) / b.STEP[pj] ** 2
                else:
                    v = [f({pj: sj, pk: sk}) for sj, sk in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
                    d2 = (v[0][0] - v[1][0] - v[2][0] + v[3][0]) / (4 * b.STEP[pj] * b.STEP[pk])
                    d2a = (v[0][1] - v[1][1] - v[2][1] + v[3][1]) / (4 * b.STEP[pj] * b.STEP[pk])
                F[j, k] = F[k, j] = float(-d2.sum() + n * d2a)
        out["F_H"] = F
    return out


# --------------------------------------------------------------------------- one set
def run_set(
    cal: Calib,
    seed: int,
    n_target: int,
    channels: list[str],
    nz_pop: int = NZ_POP_R2,
    nz_event: int = NZ_EVENT_R2,
    hessian: bool = True,
) -> dict[str, Any]:
    """One model-drawn set: draw, noise, combs, scores (and F_H) per information channel."""
    ss = np.random.SeedSequence(seed)
    r_draw, r_noise, *r_comb = (np.random.default_rng(s) for s in ss.spawn(2 + 3))
    ev = draw_events(cal, n_target, r_draw)
    dhat = ev.dL + ev.sig_dL * r_noise.standard_normal(ev.n)
    zg = event_zgrid_r2(ev, cal.zmax, nz_event)
    scens = b.make_scenarios(b._COSMO_FID)
    out: dict[str, Any] = {"z": ev.z, "census": {}}
    for ch in channels:
        if ch == "POP":
            m = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, None)
            out[ch] = derivatives(m, zg, None, None, dhat, nz_pop, hessian)
            continue
        isc = [s.name for s in scens].index(ch)
        sc = scens[isc]
        C, spec, census = b.build_comb(ev, zg, sc, b._COSMO_FID, r_comb[isc], cal.zmax)
        mem_guard(f"build_comb {ch}")
        out["census"][ch] = census
        m = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, sc)
        out[ch] = derivatives(m, zg, C, spec, dhat, nz_pop, hessian)
    return out


# --------------------------------------------------------------------------- provenance
def git_head(repo: Path) -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True
    ).stdout.strip()


def assert_clean(repo: Path) -> None:
    """Host rule: every number-producing run starts with a clean analysis/ and test tree."""
    st = subprocess.run(
        ["git", "status", "--porcelain", "--", "analysis", "darksiren_emri_test"],
        cwd=repo,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if st:
        raise SystemExit(f"STOP: analysis/ or darksiren_emri_test/ is dirty:\n{st}")


def write_meta(out: Path, repo: Path, extra: dict[str, Any]) -> dict[str, Any]:
    meta = {
        "git_commit": git_head(repo),
        "timestamp": _dt.datetime.now(_dt.UTC).isoformat(),
        "argv": sys.argv,
        "inputs": {k: v[1] for k, v in b.TABLES.items()},
        "registration": ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md",
        "module_files": {"expected_fisher": __file__, "budget": b.__file__},
        "python": sys.executable,
        **extra,
    }
    (out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return meta


def calib_dict(cal: Calib) -> dict[str, Any]:
    return {
        "table": cal.table,
        "kappa0": cal.kappa0,
        "selection": cal.sel.__dict__,
        "zmax": cal.zmax,
        "pdet_edge_at_z3_heaviest_Mz": cal.pdet_edge_3,
        "n_table": cal.n_table,
    }


def save_sets(path: Path, sets: list[dict[str, Any]], channels: list[str]) -> None:
    arrs: dict[str, Arr] = {"z": np.stack([s["z"] for s in sets])}
    for i, ch in enumerate(channels):
        arrs[f"scores_{i}"] = np.stack([s[ch]["scores"] for s in sets])
        if "F_H" in sets[0][ch]:
            arrs[f"FH_{i}"] = np.stack([s[ch]["F_H"] for s in sets])
    np.savez_compressed(path, **arrs)  # type: ignore[arg-type]


# --------------------------------------------------------------------------- commands
def cmd_probe(args: argparse.Namespace) -> int:
    t0 = time.time()
    cal = calibrate(args.repo, "seed61000")
    t1 = time.time()
    run_set(cal, SEED_PROBE, cal.n_table, ["LSST+Euclid photometry"])
    t2 = time.time()
    rss = mem_guard("probe end")
    args.out.mkdir(parents=True, exist_ok=True)
    write_meta(
        args.out,
        args.repo,
        {"seed": SEED_PROBE, "set_wall_s": t2 - t1, "total_wall_s": t2 - t0, "ru_maxrss_kb": rss},
    )
    print(
        f"probe set wall {t2 - t1:.1f} s; total wall {t2 - t0:.1f} s; peak RSS {rss / 1024:.0f} MB"
    )
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    channels = args.channels.split(",") if args.channels else CHANNELS
    cal = calibrate(args.repo, args.table)
    seeds = [SEED_BLOCK[args.table] + k for k in range(args.K)]
    meta = write_meta(
        args.out,
        args.repo,
        {"table": args.table, "seeds": seeds, "K": args.K, "channels": channels, **calib_dict(cal)},
    )
    sets = []
    census = []
    for k, sd in enumerate(seeds):
        t = time.time()
        s = run_set(cal, sd, cal.n_table, channels, hessian=not args.no_hessian)
        census.append(s["census"])
        sets.append(s)
        print(f"[{args.table}] set {k + 1}/{args.K} seed {sd} {time.time() - t:.0f} s", flush=True)
    save_sets(args.out / "sets.npz", sets, channels)
    meta["census"] = census
    meta["ru_maxrss_kb"] = mem_guard("run end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def cmd_converge(args: argparse.Namespace) -> int:
    """A1 item 7: both node counts doubled on the same draws (scores only, GLADE+ and POP)."""
    assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = calibrate(args.repo, args.table)  # the standard calibration: the draws stay the same
    seeds = [SEED_BLOCK[args.table] + k for k in range(args.K)]
    channels = ["POP", "GLADE+ today"]
    meta = write_meta(
        args.out,
        args.repo,
        {
            "table": args.table,
            "seeds": seeds,
            "K": args.K,
            "channels": channels,
            "nz_pop": 2 * NZ_POP_R2,
            "nz_event": 2 * NZ_EVENT_R2,
            **calib_dict(cal),
        },
    )
    sets = []
    for k, sd in enumerate(seeds):
        sets.append(
            run_set(cal, sd, cal.n_table, channels, 2 * NZ_POP_R2, 2 * NZ_EVENT_R2, hessian=False)
        )
        print(f"[converge {args.table}] set {k + 1}/{args.K}", flush=True)
    save_sets(args.out / "sets.npz", sets, channels)
    meta["ru_maxrss_kb"] = mem_guard("converge end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def cmd_diagnostic(args: argparse.Namespace) -> int:
    """A1 item 12: observed information on the frozen table with (b) and (c), else as round 1."""
    assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = calibrate(args.repo, args.table)
    ev = b.load_events(args.repo, args.table, b._COSMO_FID)
    zg = event_zgrid_r2(ev, cal.zmax)
    gl = b.make_scenarios(b._COSMO_FID)[0]
    seeds = [SEED_DIAG + r for r in range(b.N_REAL)]
    write_meta(args.out, args.repo, {"table": args.table, "seeds": seeds, **calib_dict(cal)})
    res: dict[str, list[Arr]] = {"POP": [], "GLADE+ today": []}
    for sd in seeds:
        rng = np.random.default_rng(sd)
        dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
        pop = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, None)
        res["POP"].append(derivatives(pop, zg, None, None, dhat, grad_params=P5)["F_H"])
        C, spec, _ = b.build_comb(ev, zg, gl, b._COSMO_FID, rng, cal.zmax)
        mm = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, gl)
        res["GLADE+ today"].append(derivatives(mm, zg, C, spec, dhat, grad_params=P5)["F_H"])
        print(f"[diagnostic {args.table}] seed {sd}", flush=True)
    np.savez_compressed(
        args.out / "observed.npz",
        FH_POP=np.stack(res["POP"]),
        FH_GLADE=np.stack(res["GLADE+ today"]),
    )
    meta = json.loads((args.out / "run_metadata.json").read_text())
    meta["ru_maxrss_kb"] = mem_guard("diagnostic end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("probe", "run", "converge", "diagnostic"):
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, required=True)
        p.add_argument("--repo", type=Path, default=Path("."))
        p.add_argument("--table", choices=list(SEED_BLOCK), default="seed61000")
        p.add_argument("--K", type=int, default=K_DEFAULT)
        p.add_argument("--channels", default="")
        p.add_argument("--no_hessian", action="store_true")
    args = ap.parse_args(argv)
    if args.K not in (8, 16):
        raise SystemExit("K is 16, or 8 by the probe rule (A1 item 10)")
    return {
        "probe": cmd_probe,
        "run": cmd_run,
        "converge": cmd_converge,
        "diagnostic": cmd_diagnostic,
    }[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
