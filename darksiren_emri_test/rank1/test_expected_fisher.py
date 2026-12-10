"""Regression tests for the Rank-1 expected-Fisher module (mission M316, addendum A1 section 6)."""

import numpy as np
import numpy.typing as npt
import pytest

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef

Arr = npt.NDArray[np.float64]


def _calib(c0: float, c1: float, c2: float, kappa0: float = -1.3) -> ef.Calib:
    return ef.Calib(
        table="synthetic",
        kappa0=kappa0,
        sel=b.Selection(c0=c0, c1=c1, c2=c2, sig=0.45),
        zmax=3.0,
        pdet_edge_3=0.0,
        c_tab=np.array([0.5, 1.0, 2.0]),
        aeff_tab=np.array([1e-4, 2e-4, 3e-4]),
        snr_tab=np.array([30.0, 40.0, 50.0]),
        n_table=3,
    )


@pytest.fixture(scope="module")
def cal() -> ef.Calib:
    """Synthetic calibration, linear horizon in ln M_z (no tables loaded)."""
    return _calib(float(np.log(6.0)), 0.3, 0.0)


@pytest.fixture(scope="module")
def cal_quad() -> ef.Calib:
    """Synthetic calibration with a quadratic horizon (kink + M_z-dependent selection)."""
    return _calib(float(np.log(4.0)), 0.25, -0.05)


@pytest.fixture(scope="module")
def drawn(cal: ef.Calib) -> b.Events:
    return ef.draw_events(cal, 3000, np.random.default_rng(3))


def test_gaussian_toy_opg_equals_fisher() -> None:
    """(L-a) E[score^2] = mu'^2 / sigma^2 for d ~ N(theta^2, sigma)."""
    rng = np.random.default_rng(1)
    th0, sig, n, eps = 1.3, 0.5, 20000, 1e-5
    d = rng.normal(th0**2, sig, n)

    def lnl(th: float) -> Arr:
        return np.asarray(-0.5 * ((d - th**2) / sig) ** 2)

    score = (lnl(th0 + eps) - lnl(th0 - eps)) / (2 * eps)
    exact = (2 * th0) ** 2 / sig**2
    se = np.std(score**2) / np.sqrt(n)
    assert abs(np.mean(score**2) - exact) < 3 * se


def test_zero_prior_width_marginal_equals_conditional() -> None:
    """(L-c) vanishing prior widths: sigma_marg = F_hh^-1/2."""
    rng = np.random.default_rng(7)
    A = rng.standard_normal((5, 5))
    F = A @ A.T + 5 * np.eye(5)
    out = b.sigmas(F, ef.P5, prior_scale=1e-6)
    assert out["marg"] == pytest.approx(F[0, 0] ** -0.5, rel=1e-3)
    assert out["marg"] == pytest.approx(out["cond"], rel=1e-3)


def test_draw_selection_consistency(cal: ef.Calib, drawn: b.Events) -> None:
    """(L-d) drawn events are detectable, in range, and alpha matches a hand Monte Carlo."""
    ev = drawn
    assert np.all(ev.snr >= b.SNR_THR)
    assert ev.z.min() >= 1e-3 and ev.z.max() <= cal.zmax
    msrc = ev.Mz / (1 + ev.z)
    assert msrc.min() >= 1e4 * (1 - 1e-9) and msrc.max() <= 1e7 * (1 + 1e-9)

    cosmo = b._COSMO_FID
    zg = ef.zgrid_pop(cal.zmax)
    pz = b.ppop(zg, cal.kappa0, cosmo, b.FID["h"])
    zx, zc = ef._inv_cdf_sampler(zg, pz)
    lm = np.linspace(4.0, 7.0, 3001)
    mx, mc = ef._inv_cdf_sampler(lm, b.phi_dex(lm, b.FID["s"]))
    rng = np.random.default_rng(11)
    n = 600000
    z = np.interp(rng.random(n), zc, zx)
    mz = 10 ** np.interp(rng.random(n), mc, mx) * (1 + z)
    dl = cosmo.dL(z, b.FID["h"])
    ok = np.log(dl) < cal.sel.mu(np.log(mz)) + cal.sel.sig * rng.standard_normal(n)
    i_pop = float(np.trapezoid(pz, zg))
    mc_alpha = i_pop * ok.mean()
    a = ef.alpha_r2({**b.FID}, cal.sel, cal.kappa0, cal.zmax)
    assert ok.sum() > 2000
    assert a == pytest.approx(mc_alpha, rel=0.05)


def test_error_scaling(cal: ef.Calib, drawn: b.Events) -> None:
    """(L-e) sigma_dL SNR / d_L is one of c_tab; aeff SNR^2 is one of aeff_tab snr_tab^2."""
    ev = drawn
    c = ev.sig_dL * ev.snr / ev.dL
    rel = np.abs(c[:, None] / cal.c_tab[None, :] - 1.0).min(axis=1)
    assert rel.max() < 1e-10
    assert np.all(ev.aeff > 0)
    a2 = ev.aeff * ev.snr**2
    tab = cal.aeff_tab * cal.snr_tab**2
    rel_a = np.abs(a2[:, None] / tab[None, :] - 1.0).min(axis=1)
    assert rel_a.max() < 1e-9


def test_alpha_converged_at_zmax() -> None:
    """(L-f) ln alpha(z_max=3) = ln alpha(z_max=4) to 1e-4 with a tiny edge P_det."""
    c = _calib(float(np.log(3.0)), 0.1, 0.0)
    cosmo = b._COSMO_FID
    d3 = cosmo.dL(np.array([3.0]), b.FID["h"])
    lnmz_heavy = np.array([np.log(1e6 * 4.0)])
    assert float(c.sel.pdet(d3, lnmz_heavy)[0]) < 1e-4
    a3 = ef.alpha_r2({**b.FID}, c.sel, c.kappa0, 3.0)
    a4 = ef.alpha_r2({**b.FID}, c.sel, c.kappa0, 4.0)
    assert abs(np.log(a3) - np.log(a4)) < 1e-4


def test_alpha_grid_converged(cal: ef.Calib) -> None:
    """(L-g) 3000 vs 6000 nodes in ln(1+z)."""
    a1 = ef.alpha_r2({**b.FID}, cal.sel, cal.kappa0, cal.zmax, nz=3000)
    a2 = ef.alpha_r2({**b.FID}, cal.sel, cal.kappa0, cal.zmax, nz=6000)
    assert abs(np.log(a1) - np.log(a2)) < 1e-4


def test_mean_comb_contrast_is_one() -> None:
    """(L-h) the catalogue contrast C averages to 1 over Poisson draws (no host)."""
    cosmo = b._COSMO_FID
    n = 5
    z = np.linspace(0.2, 0.6, n)
    dl = cosmo.dL(z, b.FID["h"])
    ev = b.Events(
        name="t",
        Mz=np.full(n, 5e5) * (1 + z),
        dL=dl,
        sig_dL=0.05 * dl,
        snr=np.full(n, 30.0),
        aeff=np.full(n, 1e-2),
        z=z,
    )
    sc = b.Scenario("t", 0.04, 0.0, 0, np.linspace(1e-4, 4, 50), np.full(50, 12.4))
    zg = ef.event_zgrid_r2(ev, 3.0)
    acc = np.zeros_like(zg)
    nrep = 100
    for k in range(nrep):
        C, _, _ = b.build_comb(ev, zg, sc, cosmo, np.random.default_rng(1000 + k), 3.0)
        acc += C
    mean = acc / nrep
    assert abs(float(mean.mean()) - 1.0) < 0.03
    assert np.all(np.isfinite(mean))


def _lnnum_shift(ev: b.Events, m: b.Model, zg: Arr, dhat: Arr) -> Arr:
    """(d/ds + d/dkappa) ln num_i by central differences with budget.STEP."""

    def f(**off: float) -> Arr:
        par = {**b.FID}
        for k, v in off.items():
            par[k] += v
        return b.per_event_lnnum(par, m, zg, None, None, dhat)

    ds, dk = b.STEP["s"], b.STEP["kappa"]
    return (f(s=ds) - f(s=-ds)) / (2 * ds) + (f(kappa=dk) - f(kappa=-dk)) / (2 * dk)


def test_section5_identity_kink_and_selection(cal_quad: ef.Calib) -> None:
    """Section 5: (d_s + d_kappa) ln num_i = ln(M_z/1e5) + const; the Fisher mixed term follows."""
    rng = np.random.default_rng(5)
    ev = ef.draw_events(cal_quad, 200, rng)
    dhat = ev.dL + ev.sig_dL * rng.standard_normal(ev.n)
    zg = ef.event_zgrid_r2(ev, cal_quad.zmax)
    m = b.Model(ev, cal_quad.sel, cal_quad.kappa0, cal_quad.zmax, None)
    lnn0 = b.per_event_lnnum({**b.FID}, m, zg, None, None, dhat)
    live = lnn0 > -690
    assert live.sum() > 100
    diff = _lnnum_shift(ev, m, zg, dhat) - np.log(ev.Mz / 1e5)
    assert np.ptp(diff[live]) < 1e-4

    out = ef.derivatives(m, zg, None, None, dhat, hessian=True, grad_params=ef.P5)
    FH = out["F_H"]

    def lna(dh: float, ds: float, dk: float) -> float:
        par = {**b.FID, "h": b.FID["h"] + dh, "s": b.FID["s"] + ds, "kappa": b.FID["kappa"] + dk}
        return float(np.log(ef.alpha_r2(par, m.sel, m.kappa0, m.zmax)))

    sh, ss, sk = b.STEP["h"], b.STEP["s"], b.STEP["kappa"]

    def mixed(sx: float, name: str) -> float:
        tot = 0.0
        for sgn_h, sgn_x in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            d = {"s": 0.0, "kappa": 0.0}
            d[name] = sgn_x * sx
            tot += sgn_h * sgn_x * lna(sgn_h * sh, d["s"], d["kappa"])
        return tot / (4 * sh * sx)

    expected = ev.n * (mixed(ss, "s") + mixed(sk, "kappa"))
    got = FH[0, 2] + FH[0, 1]
    tol = max(0.02 * abs(expected), 1e-2 * abs(FH[0, 0]))
    assert abs(got - expected) < tol


def test_run_set_determinism(cal: ef.Calib) -> None:
    """Same seed gives identical scores; a different seed differs."""
    r1 = ef.run_set(cal, seed=5, n_target=60, channels=["POP"], hessian=False)
    r2 = ef.run_set(cal, seed=5, n_target=60, channels=["POP"], hessian=False)
    r3 = ef.run_set(cal, seed=6, n_target=60, channels=["POP"], hessian=False)
    assert np.array_equal(r1["POP"]["scores"], r2["POP"]["scores"])
    assert np.array_equal(r1["z"], r2["z"])
    assert not np.array_equal(r1["z"], r3["z"])
    assert not np.array_equal(r1["POP"]["scores"], r3["POP"]["scores"])


def test_probe_glade_channel_tiny_set(cal: ef.Calib) -> None:
    """Full GLADE+ channel on a tiny set: finite scores, symmetric F_H, POP a/sig_rel scores zero."""
    r = ef.run_set(cal, seed=8, n_target=40, channels=["POP", "GLADE+ today"], hessian=True)
    for ch in ("POP", "GLADE+ today"):
        assert np.all(np.isfinite(r[ch]["scores"]))
        FH = r[ch]["F_H"]
        assert np.all(np.isfinite(FH))
        assert np.allclose(FH, FH.T, rtol=1e-9, atol=1e-9 * np.abs(FH).max())
    sc = r["POP"]["scores"]
    assert np.all(sc[:, ef.P6.index("a")] == 0.0)
    assert np.all(sc[:, ef.P6.index("sig_rel")] == 0.0)
