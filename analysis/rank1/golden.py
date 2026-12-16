"""Rank 3, round 1: N golden hosts in the Rank-1 budget and joint fit (mission M342).

Registered by `.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md`. Derivation of what is new
(golden hosts on any base, the golden field draw):
`docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md` (C-10: presented /
PENDING-AUTHOR; every number is provisional until the owner approves it).

The likelihood is the approved one, unchanged. Imports budget.py, expected_fisher.py and
joint_likelihood.py unchanged; nothing under darksiren_emri/ changes (R24, C-26).

One command is one chunk: it writes OUT/result.json last and atomically, and does nothing when that
file is already there.

usage (from the worktree root):
  python -m analysis.rank1.golden reproduce --out DIR
  python -m analysis.rank1.golden fisher --base glade --N 20 --out DIR
  python -m analysis.rank1.golden frozen --table seed61000 --base glade --N 20 --out DIR
  python -m analysis.rank1.golden bitcheck|probe|gridcheck|overlap --out DIR
  python -m analysis.rank1.golden map --table seed61000 --start 0 --out DIR
  python -m analysis.rank1.golden laplace --table seed61000 --maps DIR0,DIR1,DIR2 --out DIR
  python -m analysis.rank1.golden band --k 0 --out DIR
"""

import argparse
import json
import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
from scipy.optimize import minimize

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import joint_likelihood as jl

Arr = npt.NDArray[np.float64]
BoolArr = npt.NDArray[np.bool_]

N_GOLDEN = 20
N_CURVE = [0, 5, 10, 20, 40]
K_SETS = 64
SEED0 = 192200
K_R2 = 16
SIGZ_SPEC = 0.001  # sigma_z = 0.001 (1+z): round 1 section 4
BOUND_TOL = 1e-3  # scaled coordinates
REG = ".planning/missions/M342/PREREGISTRATION_RANK3_20261216.md"
D5 = "docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md"
BASE_STREAM = {"glade": 0, "lsst": 2}  # index of the comb generator in run_set's spawn


# --------------------------------------------------------------------------- scenario and mask
def base_scenario(base: str) -> b.Scenario:
    """The catalogue every non-golden event sees: GLADE+ today, or round 1's LSST+Euclid."""
    return b.make_scenarios(b._COSMO_FID)[{"glade": 0, "lsst": 1}[base]]


def kexp(z: Arr, dl: Arr, sig_dL: Arr, aeff: Arr) -> Arr:
    """Round 1's expected candidate count at the LSST mass limit (budget.build_comb)."""
    cosmo, sc = b._COSMO_FID, base_scenario("lsst")
    sz_gw = (sig_dL / dl) * (1 + z) / cosmo.gamma(z)
    return np.asarray(b.n_cat(sc.lim(z)) * aeff * cosmo.dVdzdOmega(z, b.FID["h"]) * 4 * sz_gw)


def golden_mask(ev: b.Events, n: int) -> BoolArr:
    """The n events with the smallest expected count at the true z; the same in every base."""
    mask = np.zeros(ev.n, dtype=bool)
    if n > 0:
        mask[np.argsort(kexp(ev.z, ev.dL, ev.sig_dL, ev.aeff))[:n]] = True
    return mask


def observed_mask(ev: b.Events, dhat: Arr, n: int) -> BoolArr:
    """The same rank from observed quantities only (z from d-hat at h = 0.73)."""
    mask = np.zeros(ev.n, dtype=bool)
    d = np.maximum(dhat, 1e-6)
    z = b._COSMO_FID.z_of_dL(d, b.FID["h"])
    mask[np.argsort(kexp(z, d, ev.sig_dL, ev.aeff))[:n]] = True
    return mask


# --------------------------------------------------------------------------- field with golden hosts
@dataclass
class GoldenField(jl.Field):
    """``joint_likelihood.Field`` plus identified hosts: C = host kernel / n-bar on golden rows."""

    z_spec: Arr = field(default_factory=lambda: np.zeros(0))  # (N,) host z, nan if not golden
    sig_spec: Arr = field(default_factory=lambda: np.zeros(0))
    aeff: Arr = field(default_factory=lambda: np.zeros(0))
    scen: b.Scenario | None = None

    def golden_row(self, z: Arr, i: int) -> Arr:
        assert self.scen is not None
        sp = self.sig_spec[i]
        k = np.exp(-0.5 * ((z - self.z_spec[i]) / sp) ** 2) / (np.sqrt(2 * np.pi) * sp)
        nbar = b.n_cat(self.scen.lim(z)) * self.aeff[i] * b._COSMO_FID.dVdzdOmega(z, b.FID["h"])
        return np.asarray(k / np.maximum(nbar, 1e-300))

    def C_exact(self, zg: Arr) -> Arr:
        out = super().C_exact(zg)
        for i in np.flatnonzero(self.spec):
            out[i] = self.golden_row(zg[i], int(i))
        return out

    def C_interp(self, zg: Arr) -> Arr:
        raise NotImplementedError("golden fields use the exact sums (registration, item 2)")

    def subset(self, idx: npt.NDArray[np.int64]) -> "GoldenField":
        return GoldenField(
            zb=self.zb[idx],
            m=self.m[idx],
            lam_hat=self.lam_hat[idx],
            zhat_host=self.zhat_host[idx],
            spec=self.spec[idx],
            C_build=self.C_build[idx],
            sigz0=self.sigz0,
            z_spec=self.z_spec[idx],
            sig_spec=self.sig_spec[idx],
            aeff=self.aeff[idx],
            scen=self.scen,
        )


def golden_draw(
    ev: b.Events,
    zg: Arr,
    sc: b.Scenario,
    mask: BoolArr,
    cosmo: b.Cosmo,
    rng: np.random.Generator,
    zmax: float,
) -> GoldenField:
    """``budget.build_comb`` with its random calls repeated in number and order, the golden events
    given by ``mask`` instead of ranked at the base's own mass limit."""
    tab = b.fcat_table(b.FID["a"], b.FID["sig_rel"])
    msrc = np.log10(ev.Mz / (1 + ev.z))
    host_cat = rng.random(ev.n) < b.fcat(tab, msrc, sc.lim(ev.z))
    nw = 401
    F = GoldenField(
        zb=np.zeros((ev.n, nw)),
        m=np.zeros((ev.n, nw)),
        lam_hat=np.zeros((ev.n, nw)),
        zhat_host=np.full(ev.n, np.nan),
        spec=mask.copy(),
        C_build=np.ones_like(zg),
        sigz0=sc.sigz0,
        z_spec=np.full(ev.n, np.nan),
        sig_spec=SIGZ_SPEC * (1 + ev.z),
        aeff=ev.aeff,
        scen=sc,
    )
    zall = np.linspace(1e-3, zmax, 800)
    tot1 = np.trapezoid(b.n_cat(sc.lim(zall)) * cosmo.dVdzdOmega(zall, b.FID["h"]), zall)
    for i in range(ev.n):
        z = zg[i]
        if mask[i]:
            F.z_spec[i] = ev.z[i] + F.sig_spec[i] * rng.standard_normal()
            F.C_build[i] = F.golden_row(z, i)
            continue
        sz = sc.sigz0 * (1 + ev.z[i])
        zb = np.linspace(max(z[0] - 6 * sz, 1e-4), z[-1] + 6 * sz, nw)
        dz = zb[1] - zb[0]
        lam = (
            b.n_cat(sc.lim(zb))
            * ev.aeff[i]
            * cosmo.dVdzdOmega(zb, b.FID["h"])
            * dz
            * (1 - sc.outlier)
        )
        sb = sc.sigz0 * (1 + zb)
        Kmat = np.exp(-0.5 * ((zb[:, None] - zb[None, :]) / sb[None, :]) ** 2) / sb[None, :]
        Kmat /= Kmat.sum(axis=0, keepdims=True)
        lam_hat = Kmat @ lam
        if sc.outlier > 0:
            lam_hat = lam_hat + sc.outlier * (tot1 * ev.aeff[i]) / zmax * dz
        m = rng.poisson(lam_hat).astype(float)
        zhat_host = None
        if host_cat[i]:
            if sc.outlier > 0 and rng.random() < sc.outlier:
                zhat_host = rng.uniform(0, zmax)
            else:
                zhat_host = ev.z[i] + sz * rng.standard_normal()
        G = np.exp(-0.5 * ((z[:, None] - zb[None, :]) / sb[None, :]) ** 2) / (
            np.sqrt(2 * np.pi) * sb[None, :]
        )
        comb = G @ m
        expc = G @ lam_hat
        if zhat_host is not None:
            sh = sc.sigz0 * (1 + zhat_host)
            comb = comb + np.exp(-0.5 * ((z - zhat_host) / sh) ** 2) / (np.sqrt(2 * np.pi) * sh)
            F.zhat_host[i] = zhat_host
        ok = expc > 1e-12
        F.C_build[i] = np.where(ok, comb / np.where(ok, expc, 1.0), 1.0)
        F.zb[i], F.m[i], F.lam_hat[i] = zb, m, lam_hat
    return F


# --------------------------------------------------------------------------- data builders
def table_data(repo: Path, table: str, n: int, base: str = "glade", noise: int = 192000) -> jl.Data:
    """``joint_likelihood.table_data`` with n golden hosts and the exact contrast."""
    cosmo = b._COSMO_FID
    cal = ef.calibrate(repo, table)
    ev = b.load_events(repo, table, cosmo)
    rng = np.random.default_rng(noise)
    zg1 = b.event_zgrid(ev, cosmo)
    dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
    sc = base_scenario(base)
    fld = golden_draw(ev, zg1, sc, golden_mask(ev, n), cosmo, rng, float(1.3 * ev.z.max()))
    return jl.Data(ev=ev, dhat=dhat, fld=fld, cal=cal, scen=sc, exact_C=True)


def model_set(cal: ef.Calib, seed: int, n: int, base: str) -> tuple[jl.Data, Arr]:
    """One model-drawn set on A1's generator (``expected_fisher.run_set``), with golden hosts."""
    r_draw, r_noise, *r_comb = (
        np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(2 + 3)
    )
    ev = ef.draw_events(cal, cal.n_table, r_draw)
    dhat = ev.dL + ev.sig_dL * r_noise.standard_normal(ev.n)
    zg = ef.event_zgrid_r2(ev, cal.zmax)
    sc = base_scenario(base)
    fld = golden_draw(
        ev, zg, sc, golden_mask(ev, n), b._COSMO_FID, r_comb[BASE_STREAM[base]], cal.zmax
    )
    return jl.Data(ev=ev, dhat=dhat, fld=fld, cal=cal, scen=sc, exact_C=True), zg


def golden_only(D: jl.Data) -> jl.Data:
    """The golden events alone: same d-hat and hosts, N ln alpha with N = their number."""
    assert isinstance(D.fld, GoldenField)
    idx = np.flatnonzero(D.fld.spec)
    e = D.ev
    ev = b.Events(e.name, e.Mz[idx], e.dL[idx], e.sig_dL[idx], e.snr[idx], e.aeff[idx], e.z[idx])
    return jl.Data(
        ev=ev,
        dhat=D.dhat[idx],
        fld=D.fld.subset(idx),
        cal=D.cal,
        scen=D.scen,
        nz=D.nz,
        width=D.width,
        exact_C=True,
    )


# --------------------------------------------------------------------------- fit steps
def starts() -> list[Arr]:
    """A3 section 6: the fiducial and the two registered restarts."""
    out = [jl.fid_vec()]
    for r in jl.RESTARTS:
        s = jl.fid_vec()
        s[0], s[1] = r["h"], r["kappa"]
        out.append(s)
    return out


def scaled_bounds() -> list[tuple[float, float]]:
    return [((lo - f) / w, (hi - f) / w) for (lo, hi), f, w in zip(jl.bounds(), jl.fid_vec(), jl.W)]


def at_bound(theta: Arr) -> bool:
    x = (theta - jl.fid_vec()) / jl.W
    return any(v - lo < BOUND_TOL or hi - v < BOUND_TOL for v, (lo, hi) in zip(x, scaled_bounds()))


def map_start(D: jl.Data, start: Arr) -> dict[str, Any]:
    """One start of ``joint_likelihood.map_fit``: same objective, bounds, scaling and options."""
    f0 = jl.fid_vec()

    def obj(x: Arr) -> float:
        v = jl.lnpost(f0 + jl.W * x, D)
        return -v if np.isfinite(v) else 1e30

    n0 = D.n_eval
    r = minimize(
        obj,
        (start - f0) / jl.W,
        method="Powell",
        bounds=scaled_bounds(),
        options={"xtol": jl.XTOL, "ftol": jl.FTOL, "maxfev": jl.MAXFEV},
    )
    th = f0 + jl.W * r.x
    return {
        "start": start.tolist(),
        "theta": th.tolist(),
        "lnpost": float(-r.fun),
        "n_eval": D.n_eval - n0,
        "success": bool(r.success),
        "at_bound": at_bound(th),
    }


def combine(runs: list[dict[str, Any]], sig_cond: float) -> dict[str, Any]:
    """Best start, and whether the starts agree in h within 0.1 sig_cond."""
    hs = [r["theta"][0] for r in runs]
    best = max(runs, key=lambda r: float(r["lnpost"]))
    spread = float(max(hs) - min(hs))
    return {
        "runs": runs,
        "theta": best["theta"],
        "lnpost": best["lnpost"],
        "h_spread": spread,
        "sig_cond": sig_cond,
        "agree": spread <= 0.1 * sig_cond,
        "all_success": all(r["success"] for r in runs),
        "any_at_bound": any(r["at_bound"] for r in runs),
    }


def laplace_at(D: jl.Data, theta: Arr) -> dict[str, Any]:
    H = jl.neg_hessian(D, theta, dict(b.STEP))
    return {"H": H.tolist(), **jl.laplace(H, float(theta[0]))}


def set_grid(D: jl.Data, factor: int) -> None:
    """factor 1: 161 nodes, width 1; 2: 321, width 2; 4: 641, width 4."""
    D.nz, D.width = factor * (jl.NZ_EV - 1) + 1, float(factor)


# --------------------------------------------------------------------------- chunk plumbing
def finish(args: argparse.Namespace, res: dict[str, Any], t0: float, extra: dict[str, Any]) -> None:
    """Metadata first, then result.json by an atomic rename."""
    res["wall_s"] = time.time() - t0
    ef.write_meta(
        args.out,
        args.repo,
        {
            "registration_rank3": REG,
            "derivation_D5": D5,
            "module_files_golden": __file__,
            "steps": dict(b.STEP),
            "ru_maxrss_kb": ef.mem_guard("end"),
            **extra,
        },
    )
    tmp = args.out / "result.json.tmp"
    tmp.write_text(json.dumps(res, indent=2, default=float))
    os.replace(tmp, args.out / "result.json")
    print(json.dumps({k: v for k, v in res.items() if not isinstance(v, (list, dict))}))


def load(d: Path) -> dict[str, Any]:
    out: dict[str, Any] = json.loads((d / "result.json").read_text())
    return out


# --------------------------------------------------------------------------- item 1
def cmd_reproduce(args: argparse.Namespace) -> dict[str, Any]:
    """Round 1's frozen-table sigma_h,cond at N = 20 on the LSST base, through golden_draw."""
    cosmo = b._COSMO_FID
    ev = b.load_events(args.repo, "seed61000", cosmo)
    zmax = float(1.3 * ev.z.max())
    kappa0, sel = b.fit_kappa0(ev, cosmo, zmax)
    scens = b.make_scenarios(cosmo)
    zg = b.event_zgrid(ev, cosmo)
    mask = golden_mask(ev, N_GOLDEN)
    Fs = []
    for r in range(b.N_REAL):
        rng = np.random.default_rng(b.SEED0 + r)
        dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
        for sc in scens[:2]:  # round 1 drew the three combs from one stream, in this order
            b.build_comb(ev, zg, sc, cosmo, rng, zmax)
        fld = golden_draw(ev, zg, base_scenario("lsst"), mask, cosmo, rng, zmax)
        m = b.Model(ev, sel, kappa0, zmax, base_scenario("lsst"))
        Hev, Ha, _, _ = b.hessian_terms(m, jl.P5, zg, fld.C_build, fld.spec, dhat)
        Fs.append(b.fisher(Hev, Ha))
    got = b.sigmas(np.mean(Fs, axis=0), jl.P5)
    ref = json.loads((args.repo / "results/rank1_20261110/budget.json").read_text())
    want = ref["seed61000"]["registered"]["pointed spectroscopy (N=20)"]["all"]["FULL"]
    ratio = got["cond"] / want["cond"]
    return {"got": got, "stored": want, "ratio_cond": ratio, "ok": abs(ratio - 1) <= 0.01}


def cmd_fisher(args: argparse.Namespace) -> dict[str, Any]:
    """Expected Fisher (OPG, 5 parameters) over 64 model-drawn sets for one (base, N)."""
    cal = ef.calibrate(args.repo, "seed61000")
    Fs = []
    for k in range(K_SETS):
        D, zg = model_set(cal, SEED0 + k, args.N, args.base)
        assert D.fld is not None
        s = ef.derivatives(
            D.model(), zg, D.fld.C_build, D.fld.spec, D.dhat, hessian=False, grad_params=jl.P5
        )["scores"]
        Fs.append(s.T @ s)
        print(f"{args.base} N={args.N} set {k + 1}/{K_SETS}", flush=True)
    F = np.array(Fs)
    rng = np.random.default_rng(ef.SEED_BOOT)
    boot = [b.sigmas(F[rng.integers(0, K_SETS, K_SETS)].mean(axis=0), jl.P5) for _ in range(1000)]
    res: dict[str, Any] = {
        "base": args.base,
        "N": args.N,
        "K64": b.sigmas(F.mean(axis=0), jl.P5),
        "K16": b.sigmas(F[:K_R2].mean(axis=0), jl.P5),
        "boot_se": {q: float(np.nanstd([x[q] for x in boot])) for q in ("cond", "marg", "R")},
        "F_mean": F.mean(axis=0).tolist(),
        "F_sets": F.tolist(),
    }
    ref = json.loads((args.repo / jl.R2_DIR / "expected_fisher.json").read_text())["tables"]
    name = {("lsst", 20): "pointed spectroscopy (N=20)", ("glade", 0): "GLADE+ today"}.get(
        (args.base, args.N)
    )
    if name:
        want = ref["seed61000"][name]["FULL"]
        res["stored_round2"] = want
        res["ratio_cond_K16"] = res["K16"]["cond"] / want["cond"]
        res["ok"] = abs(res["ratio_cond_K16"] - 1) <= 0.01
    return res


def cmd_frozen(args: argparse.Namespace) -> dict[str, Any]:
    """Observed information on the frozen table (round-2 calibration), mean over 8 noise seeds."""
    cal = ef.calibrate(args.repo, args.table)
    ev = b.load_events(args.repo, args.table, b._COSMO_FID)
    zg = ef.event_zgrid_r2(ev, cal.zmax)
    sc = base_scenario(args.base)
    mask = golden_mask(ev, args.N)
    Fs = []
    for r in range(b.N_REAL):
        rng = np.random.default_rng(ef.SEED_DIAG + r)
        dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
        fld = golden_draw(ev, zg, sc, mask, b._COSMO_FID, rng, cal.zmax)
        m = b.Model(ev, cal.sel, cal.kappa0, cal.zmax, sc)
        Fs.append(ef.derivatives(m, zg, fld.C_build, fld.spec, dhat, grad_params=jl.P5)["F_H"])
    return {
        "table": args.table,
        "base": args.base,
        "N": args.N,
        "sigmas": b.sigmas(np.mean(Fs, axis=0), jl.P5),
        "cond_per_seed": [b.sigmas(F, jl.P5)["cond"] for F in Fs],
        "F_mean": np.mean(Fs, axis=0).tolist(),
        "golden_rows": np.flatnonzero(mask).tolist(),
    }


def cmd_overlap(args: argparse.Namespace) -> dict[str, Any]:
    """The golden list, and its overlap with the list ranked from observed quantities only."""
    res: dict[str, Any] = {}
    for t in ("seed61000", "seed62000"):
        ev = b.load_events(args.repo, t, b._COSMO_FID)
        dhat = ev.dL + ev.sig_dL * np.random.default_rng(192000).standard_normal(ev.n)
        g, o = golden_mask(ev, N_GOLDEN), observed_mask(ev, dhat, N_GOLDEN)
        idx = np.argsort(kexp(ev.z, ev.dL, ev.sig_dL, ev.aeff))[:N_GOLDEN]
        res[t] = {
            "rows_ranked": idx.tolist(),
            "z": ev.z[idx].tolist(),
            "frac_dL_err": (ev.sig_dL[idx] / ev.dL[idx]).tolist(),
            "snr": ev.snr[idx].tolist(),
            "kexp_lsst": kexp(ev.z, ev.dL, ev.sig_dL, ev.aeff)[idx].tolist(),
            "n_common_with_observed_rank": int(np.sum(g & o)),
            "observed_rows": np.flatnonzero(o).tolist(),
        }
    return res


# --------------------------------------------------------------------------- item 2
def cmd_bitcheck(args: argparse.Namespace) -> dict[str, Any]:
    cosmo = b._COSMO_FID
    ev = b.load_events(args.repo, "seed61000", cosmo)
    zmax, zg = float(1.3 * ev.z.max()), b.event_zgrid(ev, cosmo)
    scens = b.make_scenarios(cosmo)
    res: dict[str, Any] = {}
    for key, sc, n in (("lsst_N20", scens[2], N_GOLDEN), ("glade_N0", scens[0], 0)):
        C = []
        for which in (0, 1):
            rng = np.random.default_rng(192000)
            rng.standard_normal(ev.n)
            if which == 0:
                C.append(b.build_comb(ev, zg, sc, cosmo, rng, zmax)[0])
            else:
                C.append(golden_draw(ev, zg, sc, golden_mask(ev, n), cosmo, rng, zmax).C_build)
        res[key] = bool(np.array_equal(C[0], C[1]))
    res["ok"] = res["lsst_N20"] and res["glade_N0"]
    return res


def cmd_probe(args: argparse.Namespace) -> dict[str, Any]:
    t0 = time.time()
    D = table_data(args.repo, "seed61000", N_GOLDEN)
    set_grid(D, args.grid)
    t1 = time.time()
    for _ in range(20):
        D.c_cache.clear()  # the cost of an evaluation at a new h
        jl.lnpost(jl.fid_vec(), D)
    t2 = time.time()
    return {"setup_s": t1 - t0, "t_eval_s": (t2 - t1) / 20, "grid": args.grid}


def cmd_gridcheck(args: argparse.Namespace) -> dict[str, Any]:
    """ln L on the grid against doubled nodes and width, for the standard and the doubled grid."""
    D = table_data(args.repo, "seed61000", N_GOLDEN)
    assert D.fld is not None
    rows = []
    for h in (0.5, 0.73, 1.0):
        th = np.concatenate([[h], jl.fid_vec()[1:]])
        row: dict[str, Any] = {"h": h}
        for f in (1, 2, 4):
            set_grid(D, f)
            zg = jl.data_grid(D.dhat, D.ev.sig_dL, h, D.cal.zmax, D.nz, D.width)
            lnn = b.per_event_lnnum(
                jl.par_of(th), D.model(), zg, D.contrast(zg, h), D.fld.spec, D.dhat
            )
            g = D.fld.spec
            row[f"lnL_{f}"] = jl.lnlike(th, D)
            row[f"lnnum_golden_{f}"] = float(lnn[g].sum())
            row[f"lnnum_rest_{f}"] = float(lnn[~g].sum())
            row[f"golden_at_floor_{f}"] = int(np.sum(lnn[g] <= np.log(1e-300) + 1e-9))
        row["d_std"] = row["lnL_2"] - row["lnL_1"]
        row["d_doubled"] = row["lnL_4"] - row["lnL_2"]
        rows.append(row)
        print(row, flush=True)
    std = all(abs(r["d_std"]) <= 0.1 for r in rows)
    dbl = all(abs(r["d_doubled"]) <= 0.1 for r in rows)
    return {"rows": rows, "std_ok": std, "doubled_ok": dbl, "grid": 1 if std else 2}


def _joint_data(args: argparse.Namespace) -> jl.Data:
    D = table_data(args.repo, args.table, N_GOLDEN)
    set_grid(D, args.grid)
    return golden_only(D) if args.only else D


def cmd_map(args: argparse.Namespace) -> dict[str, Any]:
    r = map_start(_joint_data(args), starts()[args.start])
    return {"table": args.table, "only": args.only, "grid": args.grid, **r}


def cmd_laplace(args: argparse.Namespace) -> dict[str, Any]:
    mp = combine([load(Path(d)) for d in args.maps.split(",")], args.sig_cond)
    lap = laplace_at(_joint_data(args), np.array(mp["theta"]))
    return {"table": args.table, "only": args.only, "grid": args.grid, "map": mp, "laplace": lap}


def cmd_band(args: argparse.Namespace) -> dict[str, Any]:
    cal = ef.calibrate(args.repo, "seed61000")
    D, _ = model_set(cal, SEED0 + args.k, N_GOLDEN, "glade")
    set_grid(D, args.grid)
    mp = combine([map_start(D, s) for s in starts()], args.sig_cond)
    lap = laplace_at(D, np.array(mp["theta"]))
    return {"k": args.k, "seed": SEED0 + args.k, "grid": args.grid, "map": mp, "laplace": lap}


COMMANDS = {
    "reproduce": cmd_reproduce,
    "fisher": cmd_fisher,
    "frozen": cmd_frozen,
    "overlap": cmd_overlap,
    "bitcheck": cmd_bitcheck,
    "probe": cmd_probe,
    "gridcheck": cmd_gridcheck,
    "map": cmd_map,
    "laplace": cmd_laplace,
    "band": cmd_band,
}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=list(COMMANDS))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    ap.add_argument("--table", choices=list(b.TABLES), default="seed61000")
    ap.add_argument("--base", choices=["glade", "lsst"], default="glade")
    ap.add_argument("--N", type=int, choices=N_CURVE, default=N_GOLDEN)
    ap.add_argument("--start", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--grid", type=int, choices=[1, 2], default=1)
    ap.add_argument("--k", type=int, default=0)
    ap.add_argument("--only", action="store_true", help="the golden events alone")
    ap.add_argument("--maps", default="")
    ap.add_argument("--sig_cond", type=float, default=float("nan"))
    args = ap.parse_args(argv)
    if (args.out / "result.json").exists():
        print(f"skip: {args.out}/result.json present")
        return 0
    if args.cmd in ("laplace", "band") and not np.isfinite(args.sig_cond):
        raise SystemExit("--sig_cond is the frozen-table sigma_h,cond(20) of item 1")
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = COMMANDS[args.cmd](args)
    finish(args, res, t0, {"args": {k: str(v) for k, v in vars(args).items()}})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
