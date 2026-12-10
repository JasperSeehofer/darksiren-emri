"""Rank-1 round 3, item 2: the joint likelihood, the Rank-1 model's own (mission M320).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md` (A3 §4, §6).
Derivation of what is new (the posterior estimator R_post, the Laplace R_Lap, the data-centred
per-event z-grid, the frozen-table realisation as the data):
`docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md` (C-10: presented /
PENDING-AUTHOR; every number is provisional until the owner approves it).

The likelihood is the approved one, unchanged: ln L = sum_i ln numerator_i - N ln alpha
(``budget.per_event_lnnum``, ``expected_fisher.alpha_r2``), z_max 3.0, kappa0 and the horizon as
round 2 fitted them, the comb divided by its exact expectation, GLADE+ today, FULL information
channel (population only: C = 1). theta = (h, kappa, s, a, sig_rel); Omega_m fixed (C-1).

Imports budget.py and expected_fisher.py unchanged; nothing under darksiren_emri/ changes
(R24, C-26).

usage (from the worktree root; one step per process):
  python -m analysis.rank1.joint_likelihood probe --out DIR
  python -m analysis.rank1.joint_likelihood gridcheck --out DIR
  python -m analysis.rank1.joint_likelihood headline --table seed61000 --out DIR
  python -m analysis.rank1.joint_likelihood band --n_sets 64 --out DIR
  python -m analysis.rank1.joint_likelihood laplace --table seed61000 --noise 192003 --out DIR
"""

import argparse
import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
from scipy.optimize import minimize

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef

Arr = npt.NDArray[np.float64]
BoolArr = npt.NDArray[np.bool_]

P5 = ["h", "kappa", "s", "a", "sig_rel"]
H_LO, H_HI = 0.23, 1.23  # h flat on 0.73 +- 0.50
SIG_REL_MIN = 0.05
NSIG_BOUND = 5.0
SIGMA_KAPPA = 0.5
# Powell works in scaled coordinates x = (theta - fid) / W (A3 section 6)
W = np.array([0.124, 0.5, 0.3, 0.5, 0.2])
RESTARTS = [{"h": 0.85, "kappa": 0.45}, {"h": 0.61, "kappa": -0.45}]
XTOL, FTOL, MAXFEV = 1e-3, 1e-7, 3000
NZ_EV = 161
NREF = 801  # window's 401 nodes and their midpoints
SEED_NOISE = 192000
SEED_CHAIN = {"seed61000": 192800, "seed62000": 192801}
WALL_CHAIN_MIN = {"seed61000": 120.0, "seed62000": 60.0}
SEED_BAND_BOOT = 192900
N_WALKERS = 16
BLOCK = 250
N_BATCH = 20
N_COND = 401
EDGE = 0.02
R2_DIR = Path("results/rank1_r2_20261210")
A3_FILE = ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md"
D3_FILE = "docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md"


def fid_vec() -> Arr:
    return np.array([b.FID[k] for k in P5])


def prior_sd() -> Arr:
    return np.array([np.inf, SIGMA_KAPPA, b.PRIOR["s"], b.PRIOR["a"], b.PRIOR["sig_rel"]])


def bounds() -> list[tuple[float, float]]:
    f, w = fid_vec(), prior_sd()
    out = [(H_LO, H_HI)]
    for j in range(1, 5):
        out.append((f[j] - NSIG_BOUND * w[j], f[j] + NSIG_BOUND * w[j]))
    out[4] = (max(out[4][0], SIG_REL_MIN), out[4][1])
    return out


def prior_matrix(sigma_kappa: float = SIGMA_KAPPA) -> Arr:
    w = prior_sd()
    w[1] = sigma_kappa
    return np.diag([0.0] + [1.0 / x**2 for x in w[1:]])


# --------------------------------------------------------------------------- catalogue field
@dataclass
class Field:
    """Round 1's catalogue field for one table realisation (``budget.build_comb``'s draws)."""

    zb: Arr  # (N, 401) window nodes
    m: Arr  # (N, 401) counts
    lam_hat: Arr  # (N, 401) smoothed mean
    zhat_host: Arr  # (N,) host z-hat, nan if the host is not catalogued
    spec: BoolArr
    C_build: Arr  # C on the grid the field was drawn on (bit-equal to build_comb's)
    sigz0: float
    census: dict[str, float] = field(default_factory=dict)
    zr: Arr = field(default_factory=lambda: np.zeros((0, 0)))  # (N, NREF) refined window nodes
    num_r: Arr = field(default_factory=lambda: np.zeros((0, 0)))
    den_r: Arr = field(default_factory=lambda: np.zeros((0, 0)))

    def _g(self, z: Arr, i: int) -> Arr:
        sj = self.sigz0 * (1 + self.zb[i])
        return np.asarray(
            np.exp(-0.5 * ((z[:, None] - self.zb[i][None, :]) / sj[None, :]) ** 2)
            / (np.sqrt(2 * np.pi) * sj[None, :])
        )

    def host(self, zg: Arr) -> Arr:
        """Exact host term on (N, nz) nodes (0 where the host is not catalogued)."""
        zh = np.where(np.isnan(self.zhat_host), 0.0, self.zhat_host)[:, None]
        sh = self.sigz0 * (1 + zh)
        t = np.exp(-0.5 * ((zg - zh) / sh) ** 2) / (np.sqrt(2 * np.pi) * sh)
        return np.asarray(np.where(np.isnan(self.zhat_host)[:, None], 0.0, t))

    def C_exact(self, zg: Arr) -> Arr:
        """C on arbitrary (N, nz) nodes by the exact sums; C = 1 outside the window."""
        out = np.ones_like(zg)
        hz = self.host(zg)
        for i in range(len(zg)):
            G = self._g(zg[i], i)
            comb = G @ self.m[i] + hz[i]
            expc = G @ self.lam_hat[i]
            ok = expc > 1e-12
            c = np.where(ok, comb / np.where(ok, expc, 1.0), 1.0)
            inside = (zg[i] >= self.zb[i, 0]) & (zg[i] <= self.zb[i, -1])
            out[i] = np.where(inside, c, 1.0)
        return out

    def prepare(self) -> None:
        """Exact numerator and denominator at the window's 401 nodes and midpoints."""
        n = len(self.zb)
        self.zr = np.linspace(self.zb[:, 0], self.zb[:, -1], NREF, axis=1)
        self.num_r = np.zeros((n, NREF))
        self.den_r = np.zeros((n, NREF))
        for i in range(n):
            G = self._g(self.zr[i], i)
            self.num_r[i] = G @ self.m[i]
            self.den_r[i] = G @ self.lam_hat[i]
            if i % 200 == 0:
                ef.mem_guard("field prepare")

    def C_interp(self, zg: Arr) -> Arr:
        """C on (N, nz) nodes: linear interpolation of G.m and G.lam_hat on the refined window,
        exact host term; C = 1 outside the window or where the expectation vanishes."""
        z0 = self.zr[:, :1]
        dz = (self.zr[:, -1:] - z0) / (NREF - 1)
        u = (zg - z0) / dz
        inside = (u >= 0.0) & (u <= NREF - 1)
        j = np.clip(np.floor(u).astype(np.int64), 0, NREF - 2)
        w = np.clip(u - j, 0.0, 1.0)
        num = (
            np.take_along_axis(self.num_r, j, 1) * (1 - w)
            + np.take_along_axis(self.num_r, j + 1, 1) * w
        )
        den = (
            np.take_along_axis(self.den_r, j, 1) * (1 - w)
            + np.take_along_axis(self.den_r, j + 1, 1) * w
        )
        num = num + self.host(zg)
        ok = den > 1e-12
        c = np.where(ok, num / np.where(ok, den, 1.0), 1.0)
        return np.asarray(np.where(inside, c, 1.0))


def field_draw(
    ev: b.Events, zg: Arr, sc: b.Scenario, cosmo: b.Cosmo, rng: np.random.Generator, zmax: float
) -> Field:
    """``budget.build_comb`` with its random calls repeated in the same order; also returns the
    counts m, the smoothed mean lam_hat on the window zb and the host's z-hat (GLADE+ today:
    no outliers, no pointed spectroscopy)."""
    if sc.outlier > 0 or sc.n_spec > 0:
        raise ValueError("field_draw covers the GLADE+ today scenario only")
    tab = b.fcat_table(b.FID["a"], b.FID["sig_rel"])
    msrc = np.log10(ev.Mz / (1 + ev.z))
    host_cat = rng.random(ev.n) < b.fcat(tab, msrc, sc.lim(ev.z))
    C = np.ones_like(zg)
    counts = np.zeros(ev.n)
    spec = np.zeros(ev.n, dtype=bool)
    ZB = np.zeros((ev.n, 401))
    M = np.zeros((ev.n, 401))
    LH = np.zeros((ev.n, 401))
    ZH = np.full(ev.n, np.nan)
    for i in range(ev.n):
        z = zg[i]
        sz = sc.sigz0 * (1 + ev.z[i])
        zlo, zhi = max(z[0] - 6 * sz, 1e-4), z[-1] + 6 * sz
        zb = np.linspace(zlo, zhi, 401)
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
        m = rng.poisson(lam_hat).astype(float)
        zb_lo = cosmo.z_of_dL(np.array([max(ev.dL[i] - 3 * ev.sig_dL[i], 1e-4)]), 0.60)[0]
        zb_hi = cosmo.z_of_dL(np.array([ev.dL[i] + 3 * ev.sig_dL[i]]), 0.86)[0]
        counts[i] = m[(zb >= zb_lo) & (zb <= zb_hi)].sum()
        zhat_host = None
        if host_cat[i]:
            zhat_host = ev.z[i] + sz * rng.standard_normal()
        sj = sc.sigz0 * (1 + zb)
        G = np.exp(-0.5 * ((z[:, None] - zb[None, :]) / sj[None, :]) ** 2) / (
            np.sqrt(2 * np.pi) * sj[None, :]
        )
        comb = G @ m
        expc = G @ lam_hat
        if zhat_host is not None:
            sh = sc.sigz0 * (1 + zhat_host)
            comb = comb + np.exp(-0.5 * ((z - zhat_host) / sh) ** 2) / (np.sqrt(2 * np.pi) * sh)
            counts[i] += float(zb_lo <= zhat_host <= zb_hi)
            ZH[i] = zhat_host
        ok = expc > 1e-12
        C[i] = np.where(ok, comb / np.where(ok, expc, 1.0), 1.0)
        ZB[i], M[i], LH[i] = zb, m, lam_hat
    census = {
        "frac_empty": float(np.mean(counts == 0)),
        "host_catalogued_n": float(np.sum(host_cat)),
    }
    return Field(
        zb=ZB, m=M, lam_hat=LH, zhat_host=ZH, spec=spec, C_build=C, sigz0=sc.sigz0, census=census
    )


# --------------------------------------------------------------------------- data-centred grid
def data_grid(
    dhat: Arr, sig_dL: Arr, h: float, zmax: float, nz: int = NZ_EV, width: float = 1.0
) -> Arr:
    """Per-event z-grid centred on z(d_hat, h): +-width(10 sigma_z + 1 % of z), nz nodes,
    clipped to [1e-3, z_max] (A3 section 6)."""
    cosmo = b._COSMO_FID
    d = np.maximum(dhat, 1e-6)
    zc = cosmo.z_of_dL(d, h)
    sz = (sig_dL / d) * (1 + zc) / cosmo.gamma(np.maximum(zc, 1e-6))
    half = width * (10.0 * sz + 0.01 * zc)
    lo = np.maximum(zc - half, 1e-4)
    hi = zc + half
    t = np.linspace(0.0, 1.0, nz)
    return np.asarray(np.clip(lo[:, None] + (hi - lo)[:, None] * t[None, :], 1e-3, zmax))


# --------------------------------------------------------------------------- the likelihood
@dataclass
class Data:
    ev: b.Events
    dhat: Arr
    fld: Field | None  # None => population-only information channel (C = 1)
    cal: ef.Calib
    scen: b.Scenario
    nz: int = NZ_EV
    width: float = 1.0
    exact_C: bool = False
    n_eval: int = 0
    c_cache: dict[tuple[float, int, float, bool], Arr] = field(default_factory=dict)
    n_c_hits: int = 0

    def contrast(self, zg: Arr, h: float) -> Arr:
        """C on the data-centred grid at h; the grid depends on h only, so C is cached by h
        (bit-identical to recomputing it)."""
        assert self.fld is not None
        key = (h, self.nz, self.width, self.exact_C)
        if key in self.c_cache:
            self.n_c_hits += 1
            return self.c_cache[key]
        C = self.fld.C_exact(zg) if self.exact_C else self.fld.C_interp(zg)
        if len(self.c_cache) >= 32:
            self.c_cache.pop(next(iter(self.c_cache)))
        self.c_cache[key] = C
        return C

    def model(self) -> b.Model:
        return b.Model(
            self.ev, self.cal.sel, self.cal.kappa0, self.cal.zmax, self.scen if self.fld else None
        )


def par_of(theta: Arr) -> dict[str, float]:
    par = dict(b.FID)
    for k, v in zip(P5, theta):
        par[k] = float(v)
    return par


def lnlike(theta: Arr, D: Data) -> float:
    """ln L(theta) = sum_i ln numerator_i - N ln alpha, on the data-centred grid at theta's h."""
    D.n_eval += 1
    par = par_of(theta)
    zg = data_grid(D.dhat, D.ev.sig_dL, par["h"], D.cal.zmax, D.nz, D.width)
    if D.fld is None:
        C, spec = None, None
    else:
        C = D.contrast(zg, par["h"])
        spec = D.fld.spec
    lnn = b.per_event_lnnum(par, D.model(), zg, C, spec, D.dhat)
    lna = float(np.log(ef.alpha_r2(par, D.cal.sel, D.cal.kappa0, D.cal.zmax)))
    return float(lnn.sum() - D.ev.n * lna)


def in_bounds(theta: Arr) -> bool:
    return all(lo <= v <= hi for v, (lo, hi) in zip(theta, bounds()))


def lnprior(theta: Arr, sigma_kappa: float = SIGMA_KAPPA) -> float:
    if not in_bounds(theta):
        return -np.inf
    w = prior_sd()
    w[1] = sigma_kappa
    d = (theta - fid_vec())[1:] / w[1:]
    return float(-0.5 * np.sum(d**2))


def lnpost(theta: Arr, D: Data) -> float:
    lp = lnprior(np.asarray(theta))
    if not np.isfinite(lp):
        return -np.inf
    return lp + lnlike(np.asarray(theta), D)


# --------------------------------------------------------------------------- MAP and Laplace
def map_fit(D: Data, sig_cond: float) -> dict[str, Any]:
    """MAP from the fiducial and the two registered restarts (A3 section 6)."""
    f0 = fid_vec()
    starts = [f0.copy()]
    for r in RESTARTS:
        s = f0.copy()
        s[0], s[1] = r["h"], r["kappa"]
        starts.append(s)
    bx = [((lo - f) / w, (hi - f) / w) for (lo, hi), f, w in zip(bounds(), f0, W)]

    def obj(x: Arr) -> float:
        v = lnpost(f0 + W * x, D)
        return -v if np.isfinite(v) else 1e30

    runs = []
    for s in starts:
        n0 = D.n_eval
        r = minimize(
            obj,
            (s - f0) / W,
            method="Powell",
            bounds=bx,
            options={"xtol": XTOL, "ftol": FTOL, "maxfev": MAXFEV},
        )
        th = f0 + W * r.x
        runs.append(
            {
                "theta": th.tolist(),
                "lnpost": float(-r.fun),
                "n_eval": D.n_eval - n0,
                "success": bool(r.success),
            }
        )
        ef.mem_guard("map")
    hs = [r["theta"][0] for r in runs]
    agree = (max(hs) - min(hs)) <= 0.1 * sig_cond
    best = max(runs, key=lambda r: r["lnpost"])
    return {"runs": runs, "theta": best["theta"], "lnpost": best["lnpost"], "multimodal": not agree}


def neg_hessian(D: Data, theta: Arr, steps: dict[str, float]) -> Arr:
    """-d2 ln L at theta: ``budget.hessian_terms``' central-difference stencil, likelihood only."""
    P = len(P5)
    cache: dict[tuple[int, ...], float] = {}
    st = np.array([steps[k] for k in P5])

    def f(offs: tuple[int, ...]) -> float:
        if offs not in cache:
            cache[offs] = lnlike(theta + np.array(offs) * st, D)
        return cache[offs]

    zero = (0,) * P
    H = np.zeros((P, P))
    f0 = f(zero)
    for j in range(P):
        for k in range(j, P):
            if j == k:
                up = list(zero)
                up[j] = 1
                dn = list(zero)
                dn[j] = -1
                d2 = (f(tuple(up)) - 2 * f0 + f(tuple(dn))) / st[j] ** 2
            else:
                v = []
                for sj, sk in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    o = list(zero)
                    o[j], o[k] = sj, sk
                    v.append(f(tuple(o)))
                d2 = (v[0] - v[1] - v[2] + v[3]) / (4 * st[j] * st[k])
            H[j, k] = H[k, j] = -d2
    return H


def laplace(H: Arr, h_map: float, sigma_kappa: float = SIGMA_KAPPA) -> dict[str, float]:
    """R_Lap = sqrt([(H + P)^-1]_hh) sqrt(H_hh); +inf when H + P is not positive definite."""
    M = H + prior_matrix(sigma_kappa)
    ev_min = float(np.linalg.eigvalsh(M).min())
    if ev_min <= 0 or H[0, 0] <= 0:
        return {
            "R_Lap": float("inf"),
            "min_eig": ev_min,
            "sd_marg": float("nan"),
            "sd_cond": float("nan"),
            "covers": 0.0,
            "pull": float("nan"),
        }
    sm = float(np.sqrt(np.linalg.inv(M)[0, 0]))
    sc = float(1.0 / np.sqrt(H[0, 0]))
    return {
        "R_Lap": sm / sc,
        "min_eig": ev_min,
        "sd_marg": sm,
        "sd_cond": sc,
        "covers": float(abs(h_map - b.FID["h"]) <= sm),
        "pull": (h_map - b.FID["h"]) / sm,
    }


# --------------------------------------------------------------------------- posterior
def cond_sd(D: Data, n: int = N_COND) -> dict[str, Any]:
    """Conditional s.d. of h (nuisances at the fiducials), flat prior on [0.23, 1.23]."""
    f0 = fid_vec()

    def grid_sd(hg: Arr) -> tuple[float, float, Arr]:
        ll = np.array([lnlike(np.concatenate([[h], f0[1:]]), D) for h in hg])
        p = np.exp(ll - ll.max())
        p /= np.trapezoid(p, hg)
        mu = float(np.trapezoid(hg * p, hg))
        sd = float(np.sqrt(np.trapezoid((hg - mu) ** 2 * p, hg)))
        return mu, sd, p

    hg = np.linspace(H_LO, H_HI, n)
    mu, sd, p = grid_sd(hg)
    edge_mass = float(np.trapezoid(np.where((hg < H_LO + EDGE) | (hg > H_HI - EDGE), p, 0.0), hg))
    out: dict[str, Any] = {"mean": mu, "sd": sd, "edge_mass": edge_mass, "refined": False}
    if True:
        hg2 = np.linspace(max(H_LO, mu - 8 * sd), min(H_HI, mu + 8 * sd), n)
        mu2, sd2, _ = grid_sd(hg2)
        out.update({"mean_coarse": mu, "sd_coarse": sd, "mean": mu2, "sd": sd2, "refined": True})
    return out


def batch_R(hs: Arr, sd_cond: float, n_batch: int = N_BATCH) -> tuple[float, float]:
    """hs (steps, walkers): R from the pooled chain and its batch-means Monte Carlo error."""
    R = float(np.std(hs) / sd_cond)
    nb = len(hs) // n_batch
    vals = [np.std(hs[i * nb : (i + 1) * nb]) / sd_cond for i in range(n_batch)]
    return R, float(np.std(vals, ddof=1) / np.sqrt(n_batch))


def run_chain(
    D: Data, theta_map: Arr, cov0: Arr, seed: int, wall_min: float, log: Path
) -> dict[str, Any]:
    import emcee

    rng = np.random.default_rng(seed)
    p0: list[Arr] = []
    while len(p0) < N_WALKERS:
        x = rng.multivariate_normal(theta_map, cov0)
        if in_bounds(x):
            p0.append(x)
    sampler = emcee.EnsembleSampler(N_WALKERS, len(P5), lnpost, args=(D,))
    sampler.random_state = np.random.RandomState(seed).get_state()
    t0 = time.time()
    state: Any = np.array(p0)
    tau_prev = np.inf
    converged = False
    hist = []
    while True:
        state = sampler.run_mcmc(state, BLOCK, progress=False)
        n = sampler.iteration
        tau = emcee.autocorr.integrated_time(sampler.get_chain(), quiet=True)
        tmax = float(np.max(tau))
        moved = abs(tmax - tau_prev) / tmax
        hist.append(
            {
                "steps": n,
                "tau": tau.tolist(),
                "tau_max": tmax,
                "moved": moved,
                "wall_s": time.time() - t0,
            }
        )
        with log.open("a") as fh:
            fh.write(json.dumps(hist[-1]) + "\n")
        ef.mem_guard("chain")
        if n >= 30 * tmax and moved < 0.05:
            converged = True
            break
        if time.time() - t0 > wall_min * 60:
            break
        tau_prev = tmax
    tmax = hist[-1]["tau_max"]
    burn = int(np.ceil(2 * tmax))
    chain = sampler.get_chain()[burn:]
    return {
        "converged": converged,
        "steps": int(sampler.iteration),
        "tau_max": tmax,
        "burn": burn,
        "history": hist,
        "acceptance": float(np.mean(sampler.acceptance_fraction)),
        "chain": chain,
        "wall_s": time.time() - t0,
    }


def reweight(chain: Arr, sd_cond: float, tau_max: float, sigma_new: float) -> dict[str, float]:
    """R at a narrower kappa prior by importance weights N(k;0,s')/N(k;0,0.5)."""
    x = chain.reshape(-1, chain.shape[-1])
    k = x[:, 1] - b.FID["kappa"]
    lw = -0.5 * k**2 * (1 / sigma_new**2 - 1 / SIGMA_KAPPA**2)
    w = np.exp(lw - lw.max())
    ess = float(w.sum() ** 2 / np.sum(w**2) / max(tau_max, 1.0))
    mu = float(np.sum(w * x[:, 0]) / w.sum())
    sd = float(np.sqrt(np.sum(w * (x[:, 0] - mu) ** 2) / w.sum()))
    return {"sigma_kappa": sigma_new, "R": sd / sd_cond, "ess": ess, "resolved": float(ess >= 500)}


# --------------------------------------------------------------------------- data builders
def table_data(repo: Path, table: str, noise_seed: int, pop_only: bool = False) -> Data:
    """The frozen table through round 1's realisation recipe (budget.realisation): d_hat and
    the GLADE+ comb from default_rng(noise_seed), the field drawn on round 1's grid."""
    cosmo = b._COSMO_FID
    cal = ef.calibrate(repo, table)
    ev = b.load_events(repo, table, cosmo)
    zmax_r1 = float(1.3 * ev.z.max())
    rng = np.random.default_rng(noise_seed)
    zg1 = b.event_zgrid(ev, cosmo)
    dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
    gl = b.make_scenarios(cosmo)[0]
    fld = field_draw(ev, zg1, gl, cosmo, rng, zmax_r1)
    if not pop_only:
        fld.prepare()
    return Data(ev=ev, dhat=dhat, fld=None if pop_only else fld, cal=cal, scen=gl)


def bitcheck_table(repo: Path, table: str, noise_seed: int) -> bool:
    """C from field_draw equals budget.build_comb's on round 1's grid, bit for bit."""
    cosmo = b._COSMO_FID
    ev = b.load_events(repo, table, cosmo)
    zmax_r1 = float(1.3 * ev.z.max())
    zg1 = b.event_zgrid(ev, cosmo)
    gl = b.make_scenarios(cosmo)[0]
    r1 = np.random.default_rng(noise_seed)
    r1.standard_normal(ev.n)
    C_ref, _, _ = b.build_comb(ev, zg1, gl, cosmo, r1, zmax_r1)
    r2 = np.random.default_rng(noise_seed)
    r2.standard_normal(ev.n)
    fld = field_draw(ev, zg1, gl, cosmo, r2, zmax_r1)
    return bool(np.array_equal(fld.C_build, C_ref))


def band_set(cal: ef.Calib, seed: int) -> tuple[Data, Arr, Arr]:
    """One model-drawn set on A1's generator (expected_fisher.run_set's spawn): returns the data,
    A1's grid and the true z."""
    ss = np.random.SeedSequence(seed)
    r_draw, r_noise, *r_comb = (np.random.default_rng(s) for s in ss.spawn(2 + 3))
    ev = ef.draw_events(cal, cal.n_table, r_draw)
    dhat = ev.dL + ev.sig_dL * r_noise.standard_normal(ev.n)
    zgA1 = ef.event_zgrid_r2(ev, cal.zmax)
    gl = b.make_scenarios(b._COSMO_FID)[0]
    fld = field_draw(ev, zgA1, gl, b._COSMO_FID, r_comb[0], cal.zmax)
    return Data(ev=ev, dhat=dhat, fld=fld, cal=cal, scen=gl), zgA1, ev.z


def r2_sig_cond(repo: Path, table: str) -> float:
    d = json.loads((repo / R2_DIR / "expected_fisher.json").read_text())
    return float(d["tables"][table]["GLADE+ today"]["FULL"]["cond"])


def r2_fexp(repo: Path, table: str) -> Arr:
    d = json.loads((repo / R2_DIR / "expected_fisher.json").read_text())
    return np.asarray(d["tables"][table]["GLADE+ today"]["F_exp"])[:5, :5]


# --------------------------------------------------------------------------- commands
def _meta(args: argparse.Namespace, extra: dict[str, Any]) -> dict[str, Any]:
    return ef.write_meta(
        args.out,
        args.repo,
        {
            "registration_A3": A3_FILE,
            "derivation_D3": D3_FILE,
            "module_files_joint": __file__,
            "steps": dict(b.STEP),
            **extra,
        },
    )


def _finish(args: argparse.Namespace, meta: dict[str, Any], res: dict[str, Any], name: str) -> None:
    meta["ru_maxrss_kb"] = ef.mem_guard("end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    (args.out / name).write_text(json.dumps(res, indent=2, default=float))


def _apply_steps(half: bool) -> dict[str, float]:
    steps = dict(b.STEP)
    if half:
        steps = {k: v / 2 for k, v in steps.items()}
    return steps


def cmd_probe(args: argparse.Namespace) -> int:
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    meta = _meta(
        args,
        {
            "table": "seed61000",
            "noise_seed": SEED_NOISE,
            "doubled": args.doubled,
            "exact_C": args.exact_C,
        },
    )
    t0 = time.time()
    D = table_data(args.repo, "seed61000", SEED_NOISE)
    _configure(D, args)
    t1 = time.time()
    th = fid_vec()
    for _ in range(20):
        lnpost(th, D)
    t2 = time.time()
    res = {"setup_s": t1 - t0, "per_eval_s": (t2 - t1) / 20, "ru_maxrss_kb": ef.mem_guard("probe")}
    _finish(args, meta, res, "probe.json")
    print(
        f"probe: per evaluation {res['per_eval_s']:.3f} s; setup {res['setup_s']:.0f} s; peak RSS {res['ru_maxrss_kb'] / 1024:.0f} MB"
    )
    return 0


def cmd_gridcheck(args: argparse.Namespace) -> int:
    """Bit check of the field, interpolation check, grid check and score check (A3 §4, §6)."""
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    meta = _meta(args, {"table": "seed61000", "noise_seed": SEED_NOISE})
    res: dict[str, Any] = {}
    res["field_bit_identical_to_build_comb"] = bitcheck_table(args.repo, "seed61000", SEED_NOISE)
    print(f"field bit check: {res['field_bit_identical_to_build_comb']}", flush=True)
    D = table_data(args.repo, "seed61000", SEED_NOISE)
    f0 = fid_vec()
    rows = []
    for h in (0.5, 0.73, 1.0):
        th = np.concatenate([[h], f0[1:]])
        zg = data_grid(D.dhat, D.ev.sig_dL, h, D.cal.zmax)
        Ce, Ci = D.fld.C_exact(zg), D.fld.C_interp(zg)  # type: ignore[union-attr]
        d_lnC = float(
            np.max(np.abs(np.log(np.maximum(Ci, 1e-300)) - np.log(np.maximum(Ce, 1e-300))))
        )
        D.exact_C = True
        l_ex = lnlike(th, D)
        D.exact_C = False
        l_std = lnlike(th, D)
        D.nz, D.width = 2 * NZ_EV - 1, 2.0
        l_dbl = lnlike(th, D)
        D.nz, D.width = NZ_EV, 1.0
        rows.append(
            {
                "h": h,
                "max_dlnC_interp": d_lnC,
                "dlnL_interp_vs_exact": l_std - l_ex,
                "dlnL_doubled_vs_std": l_dbl - l_std,
            }
        )
        print(rows[-1], flush=True)
    res["rows"] = rows
    res["interp_ok"] = all(
        r["max_dlnC_interp"] <= 1e-3 and abs(r["dlnL_interp_vs_exact"]) <= 0.01 for r in rows
    )
    res["grid_ok_lnL"] = all(abs(r["dlnL_doubled_vs_std"]) <= 0.1 for r in rows)
    # score check at h = 0.73 against A1's derivatives on A1's grid
    zgA1 = ef.event_zgrid_r2(D.ev, D.cal.zmax)
    fld = D.fld
    assert fld is not None
    CA1 = fld.C_exact(zgA1)
    mA = b.Model(D.ev, D.cal.sel, D.cal.kappa0, D.cal.zmax, D.scen)
    sA = ef.derivatives(mA, zgA1, CA1, fld.spec, D.dhat, hessian=False, grad_params=P5)[
        "scores"
    ].sum(axis=0)
    sM = np.zeros(5)
    for j, k in enumerate(P5):
        e = np.zeros(5)
        e[j] = b.STEP[k]
        sM[j] = (lnlike(f0 + e, D) - lnlike(f0 - e, D)) / (2 * b.STEP[k])
    F = r2_fexp(args.repo, "seed61000") + prior_matrix()
    tol = 0.01 * np.sqrt(np.diag(F))
    res["score_A1_grid"] = sA.tolist()
    res["score_data_grid"] = sM.tolist()
    res["score_tol"] = tol.tolist()
    res["grid_ok_score"] = bool(np.all(np.abs(sA - sM) <= tol))
    res["grid_ok"] = res["grid_ok_lnL"] and res["grid_ok_score"]
    print(
        {
            k: res[k]
            for k in (
                "interp_ok",
                "grid_ok_lnL",
                "grid_ok_score",
                "score_A1_grid",
                "score_data_grid",
            )
        },
        flush=True,
    )
    _finish(args, meta, res, "gridcheck.json")
    return 0


def _configure(D: Data, args: argparse.Namespace) -> None:
    if args.doubled:
        D.nz, D.width = 2 * NZ_EV - 1, 2.0
    if args.exact_C:
        D.exact_C = True


def cmd_headline(args: argparse.Namespace) -> int:
    """MAP, R_Lap, the chain, the conditional grid and the kappa reweighting on one table."""
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    seed = SEED_CHAIN[args.table]
    meta = _meta(
        args,
        {
            "table": args.table,
            "noise_seed": SEED_NOISE,
            "chain_seed": seed,
            "half_steps": args.half_steps,
            "doubled": args.doubled,
            "exact_C": args.exact_C,
        },
    )
    D = table_data(args.repo, args.table, SEED_NOISE)
    _configure(D, args)
    sc0 = r2_sig_cond(args.repo, args.table)
    res: dict[str, Any] = {"table": args.table}
    t0 = time.time()
    mp = map_fit(D, sc0)
    res["map"] = mp
    print(
        f"MAP {mp['theta']} multimodal={mp['multimodal']} ({time.time() - t0:.0f} s, {D.n_eval} evals)",
        flush=True,
    )
    th = np.array(mp["theta"])
    H = neg_hessian(D, th, _apply_steps(args.half_steps))
    lap = laplace(H, th[0])
    res["H"] = H.tolist()
    res["laplace"] = lap
    res["n_eval_map_plus_hessian"] = D.n_eval
    print(f"R_Lap {lap['R_Lap']:.3f} ({time.time() - t0:.0f} s)", flush=True)
    (args.out / "pre_chain.json").write_text(json.dumps(res, indent=2, default=float))
    M = H + prior_matrix()
    if np.linalg.eigvalsh(M).min() > 0:
        cov0, init = np.asarray(np.linalg.inv(M), dtype=float), "laplace"
    else:
        cov0, init = (
            np.asarray(np.linalg.inv(r2_fexp(args.repo, args.table) + prior_matrix()), dtype=float),
            "round-2 F_exp + P",
        )
    ch = run_chain(
        D, th, cov0, seed, args.wall_min or WALL_CHAIN_MIN[args.table], args.out / "chain_log.jsonl"
    )
    chain = ch.pop("chain")
    np.savez_compressed(args.out / "chain.npz", chain=chain)
    res["chain"] = {**ch, "init": init}
    print(
        f"chain converged={ch['converged']} steps={ch['steps']} tau_max={ch['tau_max']:.1f} ({time.time() - t0:.0f} s)",
        flush=True,
    )
    cs = cond_sd(D)
    res["cond"] = cs
    hs = chain[:, :, 0]
    R, R_err = batch_R(hs, cs["sd"])
    q = np.percentile(hs, [0.5, 15.865, 84.135, 99.5])
    mu, sd = float(np.mean(hs)), float(np.std(hs))
    res["posterior"] = {
        "R_post": R,
        "R_post_mc_err": R_err,
        "sd_h": sd,
        "mean_h": mu,
        "pull": (mu - b.FID["h"]) / sd,
        "half_width_68": float((q[2] - q[1]) / 2),
        "q005": float(q[0]),
        "q995": float(q[3]),
        "touches_support": bool(q[0] < H_LO + EDGE or q[3] > H_HI - EDGE),
        "share_fcat_outside_window": None,
    }
    res["kappa_curve"] = [reweight(chain, cs["sd"], ch["tau_max"], s) for s in (0.125, 0.25, 0.5)]
    res["sigma_kappa_star"] = kappa_star(chain, cs["sd"], ch["tau_max"], res["kappa_curve"])
    if args.table == "seed61000":
        res["posterior"]["share_fcat_outside_window"] = share_fcat_outside(D, chain)
    res["n_eval_total"] = D.n_eval
    res["wall_s"] = time.time() - t0
    _finish(args, meta, res, "headline.json")
    print(json.dumps(res["posterior"], default=float), flush=True)
    return 0


def kappa_star(
    chain: Arr, sd_cond: float, tau_max: float, curve: list[dict[str, float]]
) -> dict[str, Any]:
    pts = [c for c in curve if c["resolved"]]
    for lo, hi in zip(pts[:-1], pts[1:]):
        if (lo["R"] - 1.30) * (hi["R"] - 1.30) <= 0:
            a, c = lo["sigma_kappa"], hi["sigma_kappa"]
            for _ in range(30):
                mid = 0.5 * (a + c)
                if (reweight(chain, sd_cond, tau_max, mid)["R"] - 1.30) * (lo["R"] - 1.30) > 0:
                    a = mid
                else:
                    c = mid
            return {"crossed": True, "sigma_kappa_star": 0.5 * (a + c)}
    return {"crossed": False, "sigma_kappa_star": None}


def share_fcat_outside(D: Data, chain: Arr, n_samp: int = 200) -> float:
    """Share of chain samples with any event having f_cat > 0.01 at a grid node outside its
    catalogue window (where C is set to 1)."""
    x = chain.reshape(-1, chain.shape[-1])
    idx = np.linspace(0, len(x) - 1, min(n_samp, len(x))).astype(int)
    hits = 0
    fld = D.fld
    assert fld is not None
    for th in x[idx]:
        par = par_of(th)
        zg = data_grid(D.dhat, D.ev.sig_dL, par["h"], D.cal.zmax, D.nz, D.width)
        logm = np.log10(D.ev.Mz)[:, None] - np.log10(1 + zg)
        f = b.fcat(b.fcat_table(par["a"], par["sig_rel"]), logm, D.scen.lim(zg))
        outside = (zg < fld.zb[:, :1]) | (zg > fld.zb[:, -1:])
        hits += int(np.any((f > 0.01) & outside))
    return hits / len(idx)


def laplace_point(D: Data, sc0: float, half: bool) -> dict[str, Any]:
    mp = map_fit(D, sc0)
    th = np.array(mp["theta"])
    H = neg_hessian(D, th, _apply_steps(half))
    return {"map": mp, "laplace": laplace(H, th[0]), "n_eval": D.n_eval}


def cmd_laplace(args: argparse.Namespace) -> int:
    """MAP and R_Lap on a table with a given noise seed (noise-seed and population-only rows)."""
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    seeds = [int(s) for s in args.noise.split(",")]
    meta = _meta(
        args,
        {
            "table": args.table,
            "noise_seeds": seeds,
            "pop_only": args.pop_only,
            "half_steps": args.half_steps,
        },
    )
    sc0 = r2_sig_cond(args.repo, args.table)
    res: dict[str, Any] = {"rows": []}
    for sd in seeds:
        t = time.time()
        D = table_data(args.repo, args.table, sd, pop_only=args.pop_only)
        _configure(D, args)
        r = laplace_point(D, sc0, args.half_steps)
        r["noise_seed"] = sd
        r["wall_s"] = time.time() - t
        res["rows"].append(r)
        print(
            f"[{args.table} noise {sd} pop_only={args.pop_only}] R_Lap {r['laplace']['R_Lap']:.3f} h_MAP {r['map']['theta'][0]:.4f} ({r['wall_s']:.0f} s)",
            flush=True,
        )
        (args.out / "laplace.json").write_text(json.dumps(res, indent=2, default=float))
    _finish(args, meta, res, "laplace.json")
    return 0


def cmd_band(args: argparse.Namespace) -> int:
    """The model band: MAP and R_Lap on model-drawn sets (A2's seeds, A1's recipe)."""
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = ef.calibrate(args.repo, "seed61000")
    seeds = [ef.SEED_BLOCK["seed61000"] + k for k in range(args.start, args.n_sets)]
    meta = _meta(args, {"seeds": seeds, "half_steps": args.half_steps, **ef.calib_dict(cal)})
    a1 = np.load(args.repo / R2_DIR / "run_seed61000" / "sets.npz")
    a1_ch = json.loads((args.repo / R2_DIR / "run_seed61000" / "run_metadata.json").read_text())[
        "channels"
    ]
    j = a1_ch.index("GLADE+ today")
    sc0 = r2_sig_cond(args.repo, "seed61000")
    outp = args.out / "band_sets.jsonl"
    for sd in seeds:
        k = sd - ef.SEED_BLOCK["seed61000"]
        t = time.time()
        D, zgA1, ztrue = band_set(cal, sd)
        row: dict[str, Any] = {"k": k, "seed": sd}
        if k < 16:
            same_z = bool(np.array_equal(ztrue, a1["z"][k]))
            mA = b.Model(D.ev, cal.sel, cal.kappa0, cal.zmax, D.scen)
            fb = D.fld
            assert fb is not None
            sA = ef.derivatives(mA, zgA1, fb.C_build, fb.spec, D.dhat, hessian=False)["scores"]
            row["bit_identical_to_A1"] = same_z and bool(np.array_equal(sA, a1[f"scores_{j}"][k]))
            if not row["bit_identical_to_A1"]:
                row["defect"] = True
        D.fld.prepare()  # type: ignore[union-attr]
        _configure(D, args)
        r = laplace_point(D, sc0, args.half_steps)
        row.update(r)
        row["wall_s"] = time.time() - t
        with outp.open("a") as fh:
            fh.write(json.dumps(row, default=float) + "\n")
        print(
            f"[band] set {k + 1} R_Lap {r['laplace']['R_Lap']:.3f} h_MAP {r['map']['theta'][0]:.4f} evals {r['n_eval']} ({row['wall_s']:.0f} s)",
            flush=True,
        )
    _finish(args, meta, {"n_sets": len(seeds)}, "band_meta.json")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("probe", "gridcheck", "headline", "band", "laplace"):
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, required=True)
        p.add_argument("--repo", type=Path, default=Path("."))
        p.add_argument("--table", choices=["seed61000", "seed62000"], default="seed61000")
        p.add_argument("--noise", default=str(SEED_NOISE))
        p.add_argument("--pop_only", action="store_true")
        p.add_argument("--half_steps", action="store_true")
        p.add_argument("--doubled", action="store_true")
        p.add_argument("--exact_C", action="store_true")
        p.add_argument("--n_sets", type=int, default=64)
        p.add_argument("--start", type=int, default=0)
        p.add_argument("--wall_min", type=float, default=0.0)
    args = ap.parse_args(argv)
    return {
        "probe": cmd_probe,
        "gridcheck": cmd_gridcheck,
        "headline": cmd_headline,
        "band": cmd_band,
        "laplace": cmd_laplace,
    }[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
