"""Tests for the misfit diagnosis (mission M344, addendum D6). No test runs a MAP."""

import numpy as np
import pytest
from scipy.stats import kstest

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import joint_likelihood as jl
from analysis.rank1 import misfit as mf
from analysis.rank1 import misfit_readout as mr
from darksiren_emri_test.rank1.test_joint_likelihood import _cal, _events


@pytest.fixture(scope="module")
def sim() -> mf.SimLaw:
    return mf.SimLaw()


def _dhat(ev: b.Events) -> mf.Arr:
    return np.asarray(ev.dL + ev.sig_dL * np.random.default_rng(3).standard_normal(ev.n))


@pytest.mark.parametrize("theta", [(0.73, 0.0, -0.43), (0.5, -0.8, 0.6), (0.9, 0.4, -0.9)])
def test_landed_law_returns_landed_likelihood(theta: tuple[float, float, float]) -> None:
    """(D6 limit a)"""
    cal, ev = _cal(), _events()
    D = jl.Data(ev, _dhat(ev), None, cal, b.make_scenarios(b._COSMO_FID)[0])
    th = np.array([*theta, b.FID["a"], b.FID["sig_rel"]])
    law = mf.landed_law(cal.kappa0, cal.zmax, ["h"])
    got = mf.lnlike(jl.par_of(th), law, cal.sel, ev, D.dhat)
    assert got == pytest.approx(jl.lnlike(th, D), rel=1e-12)


def test_table_against_direct_calls(sim: mf.SimLaw) -> None:
    r = sim.check(n=300, seed=1)
    assert r["ok"] and r["n_positive"] > 250


def test_marginals_normalised_and_cut(sim: mf.SimLaw) -> None:
    assert np.trapezoid(sim.qz, sim.zm) == pytest.approx(1.0, abs=1e-9)
    assert np.trapezoid(sim.qm, sim.mm) == pytest.approx(1.0, abs=1e-9)
    assert float(sim.q(np.array(5.0), np.array(1.501))) == 0.0
    assert float(sim.q(np.array(7.1), np.array(0.5))) == 0.0


def test_factorised_table_makes_the_variants_coincide(sim: mf.SimLaw) -> None:
    """(D6 limits b and d) q -> p_pop phi on z < 1.5 at the fiducial: B1 = B3 = the landed law cut."""
    fake = object.__new__(mf.SimLaw)
    zt, mt = np.linspace(0, 1.5, 6001), np.linspace(4, 7, 2401)
    pz = b.ppop(zt, -1.3, b._COSMO_FID, 0.73)
    ph = b.phi_dex(mt, b.FID["s"])
    fake.zm, fake.mm = zt, mt
    fake.qz, fake.qm = pz / np.trapezoid(pz, zt), ph / np.trapezoid(ph, mt)
    fake.norm = 7.0  # any constant: rho -> c rho leaves ln L unchanged
    fake.q = lambda m, z: 7.0 * fake.q_z(z) * fake.q_m(m)  # type: ignore[method-assign]
    cal, e0 = _cal(), _events(200)
    ok = e0.z < 1.0  # no event whose likelihood sits beyond the cut (the 1e-300 floor)
    ev = b.Events("t", *(getattr(e0, k)[ok] for k in ("Mz", "dL", "sig_dL", "snr", "aeff", "z")))
    ev.sig_dL = 0.05 * ev.dL
    dh, par = _dhat(ev), dict(b.FID)
    ref = mf.lnlike(par, mf.landed_law(-1.3, mf.Z_CUT, ["h"]), cal.sel, ev, dh)
    for v in ("B1", "B3"):
        law = mf.variant_law(v, fake, -1.3, 3.0)
        assert mf.lnlike(par, law, cal.sel, ev, dh) == pytest.approx(ref, abs=0.02)
    full = mf.lnlike(par, mf.landed_law(-1.3, 3.0, ["h"]), cal.sel, ev, dh)
    law2 = mf.variant_law("B2", fake, -1.3, 3.0)
    assert mf.lnlike(par, law2, cal.sel, ev, dh) == pytest.approx(full, abs=0.02)


def test_variant_draw_follows_its_law(sim: mf.SimLaw) -> None:
    law = mf.variant_law("B1", sim, 0.0, 3.0)
    z, m = mf.draw_zm(law, dict(b.FID), 20000, np.random.default_rng(5))
    assert mf.ks(z, *ef._inv_cdf_sampler(sim.zm, sim.qz)) < 1.95 / np.sqrt(20000)
    assert mf.ks(m, *ef._inv_cdf_sampler(sim.mm, sim.qm)) < 1.95 / np.sqrt(20000)


def test_pit_uniform_on_model_draws_and_ks_matches_scipy() -> None:
    cal = _cal()
    ev = ef.draw_events(cal, 4000, np.random.default_rng(2))
    p = mf.pit(ev, cal.sel)
    d = mf.ks(p, np.array([0.0, 1.0]), np.array([0.0, 1.0]))
    assert d == pytest.approx(float(kstest(p, "uniform").statistic), abs=1e-12)
    assert d < 1.95 / np.sqrt(4000)


def test_refit_selection_matches_landed_for_the_landed_density() -> None:
    cal, ev = _cal(), _events(400)
    zt = np.linspace(1e-4, 4.0, 4000)
    got = mf.refit_selection(ev, zt, b.ppop(zt, cal.kappa0, b._COSMO_FID, 0.73))
    want = b.fit_selection(ev, b._COSMO_FID, cal.kappa0)
    for k in ("c0", "c1", "c2", "sig"):
        assert getattr(got, k) == pytest.approx(getattr(want, k), abs=0.02)


def test_fit_par_and_prior_layout() -> None:
    cal, ev = _cal(), _events()
    law = mf.landed_law(cal.kappa0, cal.zmax, ["h", "s"])
    F = mf.Fit(law, cal.sel, ev, _dhat(ev))
    th = np.array([0.7, -0.1])
    assert F.par(th)["s"] == -0.1 and F.par(th)["kappa"] == 0.0
    assert F.lnpost(th) == pytest.approx(F.lnl(th) - 0.5 * (0.33 / 0.3) ** 2)
    assert F.lnpost(np.array([1.5, -0.1])) == -np.inf


def test_registered_word_rules() -> None:
    """The per-variant reading and the first-match order of the registration."""
    assert mr.reading(0.72, 0.366, -0.3, True)[0] == "REMOVES"
    assert mr.reading(0.72, 0.366, -5.0, True)[0] == "PART"
    assert mr.reading(0.50, 0.366, -2.0, True)[0] == "PART"
    assert mr.reading(0.40, 0.366, -2.0, True)[0] == "NONE"
    assert mr.reading(0.72, 0.366, -0.3, False)[0] == "NOT READ"
    r = {"B1": "REMOVES", "B2": "REMOVES", "B3": "NONE"}
    assert mr.word(True, r, None, True) == "UNDEFINED"
    assert mr.word(False, r, None, True) == "MASS LAW"
    assert mr.word(False, {**r, "B3": "REMOVES"}, None, True) == "POPULATION LAW, EITHER MARGINAL"
    assert mr.word(False, {**r, "B3": "NOT READ"}, None, True) == "POPULATION LAW, NOT SEPARABLE"
    assert mr.word(False, {**r, "B1": "NOT READ"}, True, True) == "NOT SEPARATED"
    assert mr.word(False, {**r, "B1": "NONE"}, False, True) == "DETECTION MODEL"
    part = {**r, "B1": "PART"}
    assert mr.word(False, part, True, True) == "POPULATION LAW IN PART; the rest: THE DRAW"
    assert mr.word(False, part, None, False).endswith("NOT SEPARATED, the draw not tested")
