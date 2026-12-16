"""Dark-siren misfit diagnosis, round 1 (mission M344, addendum D6).

Registration: .planning/missions/M344/PREREGISTRATION_MISFIT_20261216.md. The approved population-only
likelihood with its population density, and the alpha built from it, replaced by the tabulated law of
``Model1CrossCheck.emri_distribution`` (B1), its mass marginal (B2) or its redshift marginal (B3);
plus the control C0, the predictive checks A1-A3 and the draw test H4. Every number is provisional
until the owner approves D6. Landed modules are imported unchanged; darksiren_emri/ is only called.

Each chunk is one JSON under --out, written atomically and skipped when present.

usage:
  python -m analysis.rank1.misfit table --table seed61000 --steps repro,c0 --out DIR
  python -m analysis.rank1.misfit selfcheck --variant B1 --sets 0,1,2,3 --out DIR
  python -m analysis.rank1.misfit predictive --table seed61000 --out DIR
  python -m analysis.rank1.misfit h4draw --seeds 193000-193015 --out DIR
  python -m analysis.rank1.misfit h4ks --out DIR
"""

import argparse
import csv
import json
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
from scipy.optimize import minimize
from scipy.special import ndtr

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import joint_likelihood as jl
from analysis.rank1 import profile_pull as pp

Arr = npt.NDArray[np.float64]

REG = ".planning/missions/M344/PREREGISTRATION_MISFIT_20261216.md"
D6 = "docs/derivations/rank1_information_budget_ADDENDUM_A6_20261216.md"
Z_CUT = 1.5
M_NODES = [4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0]
R_BREAKS = [float(np.log10(1.2e5)), float(np.log10(2.5e5))]
DZ_TAB = 1e-4
H0 = b.FID["h"]
STARTS = [(0.73, 0.0), (0.85, 0.45), (0.61, -0.45)]  # (h, kappa), D3's three starts
VARIANTS = {"B1": 1, "B2": 2, "B3": 3}
FREE = {"B1": ["h"], "B2": ["h", "kappa"], "B3": ["h", "s"]}
N_SELF = 8
SEED_H4 = 193000
SEED_H4_REF = 193100
SEED_CHECK = 194000
N_WALK_KEEP = 25
N_REF = 32


# --------------------------------------------------------------------------- the tabulated law
class SimLaw:
    """q(m, z) of ``Model1CrossCheck.emri_distribution`` per dex of source mass and unit z."""

    def __init__(self) -> None:
        from darksiren_emri.cosmological_model import Model1CrossCheck

        n = int(round(Z_CUT / DZ_TAB)) + 1
        self.zt = np.linspace(0.0, Z_CUT, n)
        self.mt = np.array(M_NODES)
        # dN/dz vanishes like z at z = 0: tabulate (dN/dz)/z, which is smooth there
        zc = np.maximum(self.zt, 1e-9)
        dn = Model1CrossCheck.dN_dz_of_mass
        self.g = np.array([[dn(10**m, float(z)) / float(z) for z in zc] for m in M_NODES])
        # log10 R_emri is linear between its breaks: two values per segment, taken just inside
        edges = [4.0, *R_BREAKS, 7.0]
        e = 1e-9
        self.r_edges = np.array(edges)
        lo = [float(np.log10(Model1CrossCheck.R_emri(10 ** (x + e)))) for x in edges[:-1]]
        hi = [float(np.log10(Model1CrossCheck.R_emri(10 ** (x - e)))) for x in edges[1:]]
        self.r_lo = np.array(lo)
        self.r_slope = (np.array(hi) - self.r_lo) / (np.diff(self.r_edges) - 2 * e)
        zm = np.linspace(0.0, Z_CUT, 3001)
        mm = np.linspace(4.0, 7.0, 1201)
        wz = np.gradient(zm)
        wz[[0, -1]] *= 0.5  # trapezoid weights on the uniform grid
        qz, qm = np.zeros(len(zm)), np.zeros(len(mm))
        for i in range(0, len(zm), 200):
            part = self.q(mm[None, :], zm[i : i + 200, None])
            qz[i : i + 200] = np.trapezoid(part, mm, axis=1)
            qm += wz[i : i + 200] @ part
        self.norm = float(np.trapezoid(qz, zm))
        self.zm, self.mm = zm, mm
        self.qz, self.qm = qz / self.norm, qm / self.norm

    def rate(self, m: Arr) -> Arr:
        k = np.clip(np.searchsorted(self.r_edges, m, side="right") - 1, 0, 2)
        return np.asarray(10 ** (self.r_lo[k] + self.r_slope[k] * (m - self.r_edges[k])))

    def q(self, m: Arr, z: Arr) -> Arr:
        m, z = np.broadcast_arrays(m, z)
        # closed edges, as phi_dex: an open edge would drop half a cell from every trapezoid
        inside = (m >= 4.0) & (m <= 7.0) & (z > 0.0) & (z <= Z_CUT)
        mc, zc = np.clip(m, 4.0, 7.0), np.clip(z, 0.0, Z_CUT)
        um = (mc - 4.0) / 0.5
        i = np.clip(um.astype(np.int64), 0, len(self.mt) - 2)
        wm = um - i
        uz = zc / DZ_TAB
        j = np.clip(uz.astype(np.int64), 0, len(self.zt) - 2)
        wz = uz - j
        g = (1 - wm) * ((1 - wz) * self.g[i, j] + wz * self.g[i, j + 1]) + wm * (
            (1 - wz) * self.g[i + 1, j] + wz * self.g[i + 1, j + 1]
        )
        return np.asarray(np.where(inside & (g > 0), g * zc * self.rate(mc), 0.0))

    def q_z(self, z: Arr) -> Arr:
        return np.asarray(np.where((z > 0) & (z <= Z_CUT), np.interp(z, self.zm, self.qz), 0.0))

    def q_m(self, m: Arr) -> Arr:
        return np.asarray(np.where((m >= 4) & (m <= 7), np.interp(m, self.mm, self.qm), 0.0))

    def check(self, n: int = 50, seed: int = SEED_CHECK) -> dict[str, float]:
        """Table against direct calls at n random points: largest relative difference."""
        from darksiren_emri.cosmological_model import Model1CrossCheck

        rng = np.random.default_rng(seed)
        m = 4.0 + 3.0 * rng.random(n)
        z = Z_CUT * rng.random(n)
        d = np.array(
            [
                Model1CrossCheck.dN_dz_of_mass(10**a, float(c)) * Model1CrossCheck.R_emri(10**a)
                for a, c in zip(m, z)
            ]
        )
        t = self.q(m, z)
        pos = d > 0
        rel = float(np.max(np.abs(t[pos] / d[pos] - 1))) if pos.any() else float("nan")
        return {
            "n": n,
            "n_positive": int(pos.sum()),
            "max_rel": rel,
            "zero_where_rejected": bool(np.all(t[~pos] == 0)),
            "ok": bool(rel <= 1e-6 and np.all(t[~pos] == 0)),
        }


# --------------------------------------------------------------------------- densities rho(z, m)
Rho = Callable[[Arr, Arr, dict[str, float]], Arr]


@dataclass
class Law:
    name: str
    rho: Rho  # (z, log10 M_source, par) -> density, broadcasting
    zmax: float
    free: list[str]


def landed_law(kappa0: float, zmax: float, free: list[str], name: str = "landed") -> Law:
    """The Rank-1 population itself (D6 limit (a)); with zmax 1.5 and kappa0 = 0, row T."""

    def rho(z: Arr, m: Arr, par: dict[str, float]) -> Arr:
        pz = b.ppop(z, kappa0 + par["kappa"], b._COSMO_FID, par["h"])
        return np.asarray(pz * b.phi_dex(m, par["s"]) / b.phi_norm(par["s"]))

    return Law(name, rho, zmax, free)


def variant_law(v: str, sim: SimLaw, kappa0: float, zmax: float) -> Law:
    if v == "B1":
        return Law(v, lambda z, m, par: sim.q(m, z) / sim.norm, Z_CUT, FREE[v])
    if v == "B2":

        def rho2(z: Arr, m: Arr, par: dict[str, float]) -> Arr:
            return np.asarray(b.ppop(z, kappa0 + par["kappa"], b._COSMO_FID, par["h"]) * sim.q_m(m))

        return Law(v, rho2, zmax, FREE[v])

    def rho3(z: Arr, m: Arr, par: dict[str, float]) -> Arr:
        return np.asarray(sim.q_z(z) * b.phi_dex(m, par["s"]) / b.phi_norm(par["s"]))

    return Law("B3", rho3, Z_CUT, FREE["B3"])


# --------------------------------------------------------------------------- likelihood
def alpha(
    law: Law,
    par: dict[str, float],
    sel: b.Selection,
    nz: int = ef.NZ_POP_R2,
    nm: int = ef.NM_ALPHA,
) -> float:
    """``expected_fisher.alpha_r2`` with the density replaced by rho."""
    zg = ef.zgrid_pop(law.zmax, nz)
    lm = np.linspace(4.0, 7.0, nm)
    dl = b._COSMO_FID.dL(zg, par["h"])
    lnmz = np.log(10 ** lm[None, :] * (1 + zg[:, None]))
    pd = sel.pdet(dl[:, None] * np.ones_like(lnmz), lnmz)
    r = law.rho(zg[:, None], lm[None, :], par)
    return float(np.trapezoid(np.trapezoid(r * pd, lm, axis=1), zg))


def lnlike(
    par: dict[str, float],
    law: Law,
    sel: b.Selection,
    ev: b.Events,
    dhat: Arr,
    nz: int = jl.NZ_EV,
    width: float = 1.0,
) -> float:
    """sum_i ln numerator_i - N ln alpha (``joint_likelihood.lnlike`` at C = 1) under rho."""
    zg = jl.data_grid(dhat, ev.sig_dL, par["h"], law.zmax, nz, width)
    logm = np.log10(ev.Mz)[:, None] - np.log10(1 + zg)
    dl = b._COSMO_FID.dL(zg, par["h"])
    gw = np.exp(-0.5 * ((dhat[:, None] - dl) / ev.sig_dL[:, None]) ** 2)
    pd = sel.pdet(dl, np.log(ev.Mz)[:, None] * np.ones_like(dl))
    num = np.trapezoid(law.rho(zg, logm, par) * gw * pd, zg, axis=1)
    lnn = np.log(np.maximum(num, 1e-300))
    return float(lnn.sum() - ev.n * np.log(alpha(law, par, sel)))


@dataclass
class Fit:
    """Posterior over law.free, D3's priors, scaling, bounds and Powell options."""

    law: Law
    sel: b.Selection
    ev: b.Events
    dhat: Arr
    n_eval: int = 0

    def __post_init__(self) -> None:
        self.ix = [jl.P5.index(k) for k in self.law.free]
        self.f0 = jl.fid_vec()[self.ix]
        self.w = jl.W[self.ix]
        self.sd = jl.prior_sd()[self.ix]
        self.bx = [jl.bounds()[i] for i in self.ix]

    def par(self, th: Arr) -> dict[str, float]:
        return {**b.FID, **{k: float(v) for k, v in zip(self.law.free, th)}}

    def lnl(self, th: Arr) -> float:
        self.n_eval += 1
        return lnlike(self.par(th), self.law, self.sel, self.ev, self.dhat)

    def lnpost(self, th: Arr) -> float:
        if not all(lo <= v <= hi for v, (lo, hi) in zip(th, self.bx)):
            return -np.inf
        return self.lnl(th) - 0.5 * float(np.sum(((th - self.f0) / self.sd) ** 2))

    def powell(self, start: Arr, fixed_h: float | None = None) -> dict[str, Any]:
        k = 0 if fixed_h is None else 1

        def theta(x: Arr) -> Arr:
            t = self.f0[k:] + self.w[k:] * x
            return t if fixed_h is None else np.concatenate([[fixed_h], t])

        def obj(x: Arr) -> float:
            v = self.lnpost(theta(np.atleast_1d(x)))
            return -v if np.isfinite(v) else 1e30

        n0 = self.n_eval
        bx = [((lo - f) / w, (hi - f) / w) for (lo, hi), f, w in zip(self.bx, self.f0, self.w)]
        r = minimize(
            obj,
            (start[k:] - self.f0[k:]) / self.w[k:],
            method="Powell",
            bounds=bx[k:],
            options={"xtol": jl.XTOL, "ftol": jl.FTOL, "maxfev": jl.MAXFEV},
        )
        x = np.atleast_1d(r.x)
        at = any(v - lo < 1e-3 or hi - v < 1e-3 for v, (lo, hi) in zip(x, bx[k:]))
        return {
            "theta": theta(x).tolist(),
            "lnpost": float(-r.fun),
            "n_eval": self.n_eval - n0,
            "success": bool(r.success),
            "at_bound": bool(at),
        }

    def map(self) -> dict[str, Any]:
        runs = []
        for h, k in STARTS:
            s = {**b.FID, "h": h, "kappa": k}
            runs.append(self.powell(np.array([s[p] for p in self.law.free])))
            ef.mem_guard("map")
        best = max(runs, key=lambda r: float(r["lnpost"]))
        hs = [r["theta"][0] for r in runs]
        return {
            "free": self.law.free,
            "runs": runs,
            "theta": best["theta"],
            "lnpost": best["lnpost"],
            "all_success": all(r["success"] for r in runs),
            "h_spread": max(hs) - min(hs),
            "at_bound": best["at_bound"],
        }

    def laplace(self, th: Arr) -> dict[str, Any]:
        """(H + prior)^-1 at the MAP: landed steps, central differences."""
        st = np.array([b.STEP[k] for k in self.law.free])
        n = len(th)
        e = np.eye(n) * st
        f0 = self.lnl(th)
        H = np.zeros((n, n))
        for j in range(n):
            H[j, j] = -(self.lnl(th + e[j]) - 2 * f0 + self.lnl(th - e[j])) / st[j] ** 2
            for k in range(j + 1, n):
                d = (
                    self.lnl(th + e[j] + e[k])
                    - self.lnl(th + e[j] - e[k])
                    - self.lnl(th - e[j] + e[k])
                    + self.lnl(th - e[j] - e[k])
                )
                H[j, k] = H[k, j] = -d / (4 * st[j] * st[k])
        M = H + np.diag([0.0 if np.isinf(s) else 1 / s**2 for s in self.sd])
        ok = bool(np.linalg.eigvalsh(M).min() > 0)
        sm = float(np.sqrt(np.linalg.inv(M)[0, 0])) if ok else float("nan")
        return {
            "H": H.tolist(),
            "posdef": ok,
            "sd_marg": sm,
            "sd_cond": float(1 / np.sqrt(H[0, 0])) if H[0, 0] > 0 else float("nan"),
            "P": float((th[0] - H0) / sm) if ok else float("nan"),
        }

    def profile(self, mp: dict[str, Any]) -> dict[str, Any]:
        """P_LR (D5 section 2): the nuisances refitted with h held at 0.73."""
        th = np.array(mp["theta"])
        if len(th) == 1:
            r: dict[str, Any] = {"theta": [H0], "lnpost": self.lnpost(np.array([H0]))}
            r["success"] = True
        else:
            r = self.powell(th, fixed_h=H0)
        r["P_LR"] = pp.p_lr(float(th[0]), mp["lnpost"], r["lnpost"])
        r["profile_above_map"] = bool(r["lnpost"] > mp["lnpost"])
        return r


# --------------------------------------------------------------------------- draws
def draw_zm(law: Law, par: dict[str, float], n: int, rng: np.random.Generator) -> tuple[Arr, Arr]:
    """(z, log10 M_source) from rho: z from the marginal, then m from the conditional."""
    zg = ef.zgrid_pop(law.zmax, 3001)
    lm = np.linspace(4.0, 7.0, 601)
    marg = np.asarray(np.trapezoid(law.rho(zg[:, None], lm[None, :], par), lm, axis=1))
    x, c = ef._inv_cdf_sampler(zg, marg)
    z = np.interp(rng.random(n), c, x)
    u = rng.random(n)
    m = np.zeros(n)
    for i in range(0, n, 2000):
        r = law.rho(z[i : i + 2000, None], lm[None, :], par)
        cum = np.cumsum(0.5 * (r[:, 1:] + r[:, :-1]), axis=1)
        cum = np.concatenate([np.zeros((len(r), 1)), cum], axis=1) / cum[:, -1:]
        t = u[i : i + 2000, None]
        k = np.clip((cum <= t).sum(axis=1, keepdims=True) - 1, 0, len(lm) - 2)
        lo, hi = np.take_along_axis(cum, k, 1), np.take_along_axis(cum, k + 1, 1)
        m[i : i + 2000] = (lm[k] + (t - lo) / np.maximum(hi - lo, 1e-300) * (lm[1] - lm[0]))[:, 0]
    return z, m


def draw_set(law: Law, cal: ef.Calib, seed: int) -> tuple[b.Events, Arr]:
    """``expected_fisher.draw_events`` and ``band_set``'s noise with (z, m) from rho."""
    r_draw, r_noise, *_ = (np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(5))
    par = dict(b.FID)
    keep: dict[str, list[Arr]] = {k: [] for k in ("z", "Mz", "dL", "dhor")}
    n, nk = cal.n_table, 0
    while nk < n:
        z, m = draw_zm(law, par, ef.DRAW_BATCH, r_draw)
        mz = 10**m * (1 + z)
        dl = b._COSMO_FID.dL(z, H0)
        lnd = cal.sel.mu(np.log(mz)) + cal.sel.sig * r_draw.standard_normal(len(z))
        ok = np.log(dl) < lnd
        for k, v in (("z", z), ("Mz", mz), ("dL", dl), ("dhor", np.exp(lnd))):
            keep[k].append(v[ok])
        nk += int(ok.sum())
        ef.mem_guard("draw_set")
    a = {k: np.concatenate(v)[:n] for k, v in keep.items()}
    snr = b.SNR_THR * a["dhor"] / a["dL"]
    sig = a["dL"] * cal.c_tab[r_draw.integers(0, cal.n_table, n)] / snr
    ev = b.Events(law.name, a["Mz"], a["dL"], sig, snr, np.ones(n), a["z"])
    return ev, ev.dL + sig * r_noise.standard_normal(n)


# --------------------------------------------------------------------------- KS and checks
def ks(x: Arr, grid: Arr, cdf: Arr) -> float:
    """sup |F_emp - F| with F tabulated on grid."""
    f = np.interp(np.sort(x), grid, cdf)
    n = len(x)
    i = np.arange(1, n + 1)
    return float(max(np.max(i / n - f), np.max(f - (i - 1) / n)))


def pit(ev: b.Events, sel: b.Selection) -> Arr:
    """A3: the fitted lognormal horizon's CDF at the event's own, truncated at its d_L."""
    mu = sel.mu(np.log(ev.Mz))
    v = (np.log(ev.dL) - mu) / sel.sig
    u = v + np.log(ev.snr / b.SNR_THR) / sel.sig
    sv = ndtr(-v)
    return np.asarray(np.clip(1 - ndtr(-u) / np.maximum(sv, 1e-300), 0.0, 1.0))


def refit_selection(ev: b.Events, zt: Arr, dens: Arr) -> b.Selection:
    """``budget.fit_selection`` with N_pop(< z) from a tabulated redshift density."""
    x, c = ef._inv_cdf_sampler(zt, dens)
    lnmz = np.log(ev.Mz)
    lnhor = np.log(ev.dL * ev.snr / b.SNR_THR)
    zh = b._COSMO_FID.z_of_dL(np.exp(lnhor), H0)
    w = 1.0 / np.interp(zh, x, c)
    t = lnmz - np.log(5e5)
    A = np.stack([np.ones_like(t), t, t**2], axis=1)
    W = np.sqrt(w)[:, None]
    coef, *_ = np.linalg.lstsq(A * W, lnhor * W[:, 0], rcond=None)
    res = lnhor - A @ coef
    sig = float(np.sqrt(np.sum(w * res**2) / np.sum(w)))
    return b.Selection(float(coef[0]), float(coef[1]), float(coef[2]), sig)


# --------------------------------------------------------------------------- chunks
def write(path: Path, obj: dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, default=float))
    tmp.rename(path)


class Runner:
    def __init__(self, args: argparse.Namespace, extra: dict[str, Any]) -> None:
        ef.assert_clean(args.repo)
        args.out.mkdir(parents=True, exist_ok=True)
        self.args, self.t0 = args, time.time()
        self.extra = {
            "registration_M344": REG,
            "derivation_D6": D6,
            "module_files_misfit": __file__,
            "steps": dict(b.STEP),
            "args": {k: str(v) for k, v in vars(args).items()},
            **extra,
        }

    def chunk(self, name: str, fn: Callable[[], dict[str, Any]]) -> dict[str, Any]:
        p = self.args.out / f"{name}.json"
        if p.exists():
            print(f"skip {name}", flush=True)
        else:
            t = time.time()
            r = fn()
            r["wall_s"] = time.time() - t
            write(p, r)
            print(f"{name} {r['wall_s']:.0f} s", flush=True)
        out: dict[str, Any] = json.loads(p.read_text())
        return out

    def done(self) -> None:
        self.extra["ru_maxrss_kb"] = ef.mem_guard("end")
        self.extra["wall_s"] = time.time() - self.t0
        ef.write_meta(self.args.out, self.args.repo, self.extra)


def full_fit(R: Runner, name: str, F: Fit) -> None:
    mp = R.chunk(f"{name}_map", F.map)
    R.chunk(f"{name}_laplace", lambda: F.laplace(np.array(mp["theta"])))
    R.chunk(f"{name}_profile", lambda: F.profile(mp))
    print(name, mp["free"], mp["theta"], flush=True)


def reproduce(D: jl.Data, sc0: float) -> dict[str, Any]:
    r = jl.laplace_point(D, sc0, False)
    pr = pp.profile_fit(D, np.array(r["map"]["theta"]))
    r["profile"] = pr
    r["P_LR"] = pp.p_lr(r["map"]["theta"][0], r["map"]["lnpost"], pr["lnpost"])
    return r


def control(D: jl.Data, theta: Arr) -> dict[str, Any]:
    """C0: the per-event and alpha grids doubled at the dark MAP; the two distance relations."""
    from darksiren_emri.physical_relations import dist

    par = jl.par_of(theta)
    law = landed_law(D.cal.kappa0, D.cal.zmax, ["h"])
    base = jl.lnlike(theta, D)
    D.nz, D.width = 2 * jl.NZ_EV - 1, 2.0
    dbl = jl.lnlike(theta, D)
    D.nz, D.width = jl.NZ_EV, 1.0
    a_land = ef.alpha_r2(par, D.cal.sel, D.cal.kappa0, D.cal.zmax)
    a0 = alpha(law, par, D.cal.sel)
    az = alpha(law, par, D.cal.sel, nz=6000)
    a2 = alpha(law, par, D.cal.sel, nz=6000, nm=241)
    z = np.linspace(0.01, 1.5, 300)
    d1 = np.array([dist(float(x), h=H0) for x in z])
    rel = float(np.max(np.abs(b._COSMO_FID.dL(z, H0) / d1 - 1)))
    n = D.ev.n
    out: dict[str, Any] = {
        "lnL": base,
        "d_lnL_event_grid": dbl - base,
        "d_lnL_alpha_grid": -n * float(np.log(a2 / a_land)),
        "d_lnL_alpha_grid_z_only": -n * float(np.log(az / a_land)),
        "new_code_lnL_minus_landed": lnlike(par, law, D.cal.sel, D.ev, D.dhat) - base,
        "new_code_alpha_rel": a0 / a_land - 1,
        "distance_max_rel": rel,
    }
    out["ok"] = bool(
        abs(out["d_lnL_event_grid"]) <= 0.1 and abs(out["d_lnL_alpha_grid"]) <= 0.1 and rel <= 1e-4
    )
    return out


def dark_map(out: Path) -> Arr:
    return np.array(json.loads((out / "repro.json").read_text())["map"]["theta"])


def dark_mask(repo: Path, table: str) -> npt.NDArray[np.bool_]:
    """Hosts data_simulation drew outside the catalogue (the table's in_catalog column)."""
    rows = csv.DictReader((repo / b.TABLES[table][0]).open())
    return np.array([r["in_catalog"] == "False" for r in rows])


def dark_only(args: argparse.Namespace, D: jl.Data, law: Law) -> Fit:
    k = dark_mask(args.repo, args.table)
    e = D.ev
    ev = b.Events(e.name, e.Mz[k], e.dL[k], e.sig_dL[k], e.snr[k], e.aeff[k], e.z[k])
    return Fit(law, D.cal.sel, ev, D.dhat[k])


def dark_ks(args: argparse.Namespace, D: jl.Data) -> dict[str, Any]:
    """The dark hosts against the law they were drawn from times the landed P_det, h = 0.73."""
    cd = predicted_cdfs(D.cal, landed_law(0.0, Z_CUT, ["h"], "T"))
    ev = dark_only(args, D, landed_law(0.0, Z_CUT, ["h"], "T")).ev
    m = np.log10(ev.Mz / (1 + ev.z))
    q = [0.1, 0.5, 0.9]
    out: dict[str, Any] = {"n": ev.n, "ks": {"z": ks(ev.z, *cd["A1_z"]), "logM": 0.0}}
    out["ks"]["logM"] = ks(m, *cd["A2_logM"])
    out["quantiles_table"] = {
        "z": np.quantile(ev.z, q).tolist(),
        "logM": np.quantile(m, q).tolist(),
    }
    out["quantiles_model"] = {
        "z": np.interp(q, cd["A1_z"][1], cd["A1_z"][0]).tolist(),
        "logM": np.interp(q, cd["A2_logM"][1], cd["A2_logM"][0]).tolist(),
    }
    out["lnL_landed_fiducial_full_table"] = jl.lnlike(jl.fid_vec(), D)
    return out


def cmd_table(args: argparse.Namespace) -> int:
    steps = args.steps.split(",")
    R = Runner(args, {"table": args.table, "noise_seed": jl.SEED_NOISE})
    D = jl.table_data(args.repo, args.table, jl.SEED_NOISE, pop_only=True)
    cal = D.cal
    R.extra.update(ef.calib_dict(cal))
    sim = SimLaw()
    for st in steps:
        if st == "repro":
            R.chunk("repro", lambda: reproduce(D, jl.r2_sig_cond(args.repo, args.table)))
        elif st == "c0":
            R.chunk("c0", lambda: control(D, dark_map(args.out)))
        elif st == "tab":
            R.chunk("tabulation", lambda: dict(sim.check()))
        elif st in VARIANTS:
            law = variant_law(st, sim, cal.kappa0, cal.zmax)
            full_fit(R, st, Fit(law, cal.sel, D.ev, D.dhat))
        elif st == "B1refit":
            sel = refit_selection(D.ev, sim.zm, sim.qz)
            R.extra["selection_B1refit"] = sel.__dict__
            law = variant_law("B1", sim, cal.kappa0, cal.zmax)
            full_fit(R, st, Fit(law, sel, D.ev, D.dhat))
        elif st == "T":  # not registered: the law data_simulation's dark hosts are drawn from
            law = landed_law(0.0, Z_CUT, ["h"], "T")
            full_fit(R, "T", Fit(law, cal.sel, D.ev, D.dhat))
            zt = ef.zgrid_pop(Z_CUT)
            sel = refit_selection(D.ev, zt, b.ppop(zt, 0.0, b._COSMO_FID, H0))
            R.extra["selection_Trefit"] = sel.__dict__
            full_fit(R, "Trefit", Fit(law, sel, D.ev, D.dhat))
        elif st == "Tdark":  # not registered: row T without the catalogue hosts
            full_fit(R, "Tdark", dark_only(args, D, landed_law(0.0, Z_CUT, ["h"], "T")))
            R.chunk("Tdark_ks", lambda: dark_ks(args, D))
        else:
            raise SystemExit(f"unknown step {st}")
    R.done()
    return 0


def cmd_selfcheck(args: argparse.Namespace) -> int:
    ks_ = [int(k) for k in args.sets.split(",")]
    seeds = [SEED_CHECK + 100 * VARIANTS[args.variant] + k for k in ks_]
    R = Runner(args, {"variant": args.variant, "seeds": seeds})
    cal = ef.calibrate(args.repo, "seed61000")
    R.extra.update(ef.calib_dict(cal))
    law = variant_law(args.variant, SimLaw(), cal.kappa0, cal.zmax)
    for sd in seeds:

        def one(sd: int = sd) -> dict[str, Any]:
            ev, dhat = draw_set(law, cal, sd)
            return {"seed": sd, "z_max": float(ev.z.max()), **Fit(law, cal.sel, ev, dhat).map()}

        r = R.chunk(f"{args.variant}_set{sd}", one)
        print(sd, r["theta"], r["all_success"], flush=True)
    R.done()
    return 0


def predicted_cdfs(cal: ef.Calib, law: Law | None = None) -> dict[str, tuple[Arr, Arr]]:
    """Detected distributions of z and log10 M_source at the fiducial (default: landed model)."""
    par = dict(b.FID)
    law = law or landed_law(cal.kappa0, cal.zmax, ["h"])
    zg, lm = ef.zgrid_pop(law.zmax), np.linspace(4.0, 7.0, 601)
    lnmz = np.log(10 ** lm[None, :] * (1 + zg[:, None]))
    pd = cal.sel.pdet(b._COSMO_FID.dL(zg, H0)[:, None] * np.ones_like(lnmz), lnmz)
    r = law.rho(zg[:, None], lm[None, :], par) * pd
    return {
        "A1_z": ef._inv_cdf_sampler(zg, np.asarray(np.trapezoid(r, lm, axis=1))),
        "A2_logM": ef._inv_cdf_sampler(lm, np.asarray(np.trapezoid(r, zg, axis=0))),
        "A3_pit": (np.array([0.0, 1.0]), np.array([0.0, 1.0])),
    }


def cmd_predictive(args: argparse.Namespace) -> int:
    R = Runner(args, {"table": args.table, "seeds": [192200, 192231]})
    cal = ef.calibrate(args.repo, args.table)
    R.extra.update(ef.calib_dict(cal))
    cd = predicted_cdfs(cal)

    def stats(ev: b.Events) -> dict[str, float]:
        x = {"A1_z": ev.z, "A2_logM": np.log10(ev.Mz / (1 + ev.z)), "A3_pit": pit(ev, cal.sel)}
        return {k: ks(x[k], *cd[k]) for k in cd}

    def run() -> dict[str, Any]:
        tab = b.load_events(args.repo, args.table, b._COSMO_FID)
        sets = []
        for k in range(32):
            ss = np.random.SeedSequence(ef.SEED_BLOCK["seed61000"] + k)
            sets.append(
                stats(ef.draw_events(cal, cal.n_table, np.random.default_rng(ss.spawn(5)[0])))
            )
        t = stats(tab)
        out: dict[str, Any] = {"table": t, "sets": {k: [s[k] for s in sets] for k in t}}
        out["exceeds_all_32"] = {k: bool(t[k] > max(out["sets"][k])) for k in t}
        p = pit(tab, cal.sel)
        out["pit_deciles"] = np.histogram(p, bins=10, range=(0, 1))[0].tolist()
        return out

    r = R.chunk("predictive", run)
    print(r["table"], {k: max(v) for k, v in r["sets"].items()}, r["exceeds_all_32"])
    R.done()
    return 0


def cmd_h4draw(args: argparse.Namespace) -> int:
    from darksiren_emri.cosmological_model import Model1CrossCheck

    lo, hi = (int(x) for x in args.seeds.split("-"))
    R = Runner(args, {"seeds": [lo, hi]})
    for sd in range(lo, hi + 1):

        def one(sd: int = sd) -> dict[str, Any]:
            np.random.seed(sd)  # emcee copies NumPy's global state
            m1 = Model1CrossCheck(rng=np.random.default_rng(sd))
            s = m1.sample_emri_events(1)[:N_WALK_KEEP]
            return {
                "seed": sd,
                "logM": [float(np.log10(x.M)) for x in s],
                "z": [float(x.redshift) for x in s],
            }

        R.chunk(f"h4_{sd}", one)
    R.done()
    return 0


def cmd_h4ks(args: argparse.Namespace) -> int:
    R = Runner(args, {"seeds_ref": [SEED_H4_REF, SEED_H4_REF + N_REF - 1]})

    def run() -> dict[str, Any]:
        sim = SimLaw()
        rows = [json.loads(p.read_text()) for p in sorted(args.out.glob("h4_*.json"))]
        if len(rows) != 64:
            raise SystemExit(f"STOP: {len(rows)} sampler files, 64 expected")
        x = {k: np.concatenate([r[k] for r in rows]) for k in ("logM", "z")}
        cd = {
            "logM": ef._inv_cdf_sampler(sim.mm, sim.qm),
            "z": ef._inv_cdf_sampler(sim.zm, sim.qz),
        }
        law = variant_law("B1", sim, 0.0, Z_CUT)
        ref: dict[str, list[float]] = {"logM": [], "z": []}
        for k in range(N_REF):
            rng = np.random.default_rng(SEED_H4_REF + k)
            z, m = draw_zm(law, dict(b.FID), len(x["z"]), rng)
            ref["z"].append(ks(z, *cd["z"]))
            ref["logM"].append(ks(m, *cd["logM"]))
        got = {k: ks(x[k], *cd[k]) for k in cd}
        return {
            "n": len(x["z"]),
            "ks": got,
            "ref": ref,
            "exceeds_all_32": {k: bool(got[k] > max(ref[k])) for k in got},
        }

    r = R.chunk("h4ks", run)
    print(r["ks"], {k: max(v) for k, v in r["ref"].items()}, r["exceeds_all_32"])
    R.done()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    cmds = {
        "table": cmd_table,
        "selfcheck": cmd_selfcheck,
        "predictive": cmd_predictive,
        "h4draw": cmd_h4draw,
        "h4ks": cmd_h4ks,
    }
    for name in cmds:
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, required=True)
        p.add_argument("--repo", type=Path, default=Path("."))
        p.add_argument("--table", choices=list(b.TABLES), default="seed61000")
        p.add_argument("--steps", default="repro,c0")
        p.add_argument("--variant", choices=list(VARIANTS), default="B1")
        p.add_argument("--sets", default="0,1,2,3,4,5,6,7")
        p.add_argument("--seeds", default="193000-193015")
    args = ap.parse_args(argv)
    return cmds[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
