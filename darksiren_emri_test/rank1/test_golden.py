"""Tests for golden hosts in the Rank-1 budget and joint fit (mission M342, addendum D5 section 3).

No test runs a MAP."""

import numpy as np
import pytest

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import golden as g
from analysis.rank1 import golden_readout as gr
from analysis.rank1 import joint_likelihood as jl
from analysis.rank1.profile_pull import p_lr
from darksiren_emri_test.rank1.test_joint_likelihood import _cal, _events


@pytest.mark.parametrize(("i_scen", "n"), [(2, 20), (0, 0), (1, 0)])
def test_golden_draw_bit_identical_to_build_comb(i_scen: int, n: int) -> None:
    """(D5 1a, 1b) N = 0 on either base and N = 20 on the LSST base are build_comb's C."""
    ev = _events()
    zg = ef.event_zgrid_r2(ev, 3.0)
    sc = b.make_scenarios(b._COSMO_FID)[i_scen]
    C_ref, spec, _ = b.build_comb(ev, zg, sc, b._COSMO_FID, np.random.default_rng(4), 3.0)
    mask = g.golden_mask(ev, n)
    F = g.golden_draw(ev, zg, sc, mask, b._COSMO_FID, np.random.default_rng(4), 3.0)
    assert np.array_equal(mask, spec)
    assert np.array_equal(F.C_build, C_ref)
    assert np.allclose(F.C_exact(zg), C_ref, rtol=1e-12, atol=1e-12)


def test_mask_size_and_nesting() -> None:
    ev = _events()
    masks = [g.golden_mask(ev, n) for n in (0, 5, 10, 20)]
    assert [int(m.sum()) for m in masks] == [0, 5, 10, 20]
    assert all(np.all(hi[lo]) for lo, hi in zip(masks[:-1], masks[1:]))


def test_golden_contrast_closed_form_on_another_grid() -> None:
    ev = _events()
    sc = g.base_scenario("glade")
    mask = g.golden_mask(ev, 5)
    zg = ef.event_zgrid_r2(ev, 3.0)
    F = g.golden_draw(ev, zg, sc, mask, b._COSMO_FID, np.random.default_rng(1), 3.0)
    z2 = zg * 1.001
    C = F.C_exact(z2)
    for i in np.flatnonzero(mask):
        sp = 0.001 * (1 + ev.z[i])
        k = np.exp(-0.5 * ((z2[i] - F.z_spec[i]) / sp) ** 2) / np.sqrt(2 * np.pi) / sp
        n = b.n_cat(sc.lim(z2[i])) * ev.aeff[i] * b._COSMO_FID.dVdzdOmega(z2[i], 0.73)
        assert np.allclose(C[i], k / n, rtol=1e-12)
    sub = F.subset(np.flatnonzero(mask))
    assert np.array_equal(sub.C_exact(z2[mask]), C[mask])


def test_one_golden_event_error_limit() -> None:
    """(D5 1c) one event: sigma_h/h = sqrt((sigma_dL/d_L)^2 + (gamma sigma_s/(1+z))^2)."""
    z0, frac = 0.2, 0.02
    cosmo = b._COSMO_FID
    dl = cosmo.dL(np.array([z0]), 0.73)
    ev = b.Events(
        "one", np.array([1e6]), dl, frac * dl, np.array([100.0]), np.array([1e-4]), np.array([z0])
    )
    D = jl.Data(
        ev=ev,
        dhat=dl,
        fld=g.golden_draw(
            ev,
            b.event_zgrid(ev, cosmo),
            g.base_scenario("glade"),
            np.array([True]),
            cosmo,
            np.random.default_rng(0),
            3.0,
        ),
        cal=_cal(),
        scen=g.base_scenario("glade"),
        exact_C=True,
    )
    hg = np.linspace(0.60, 0.88, 141)
    ll = np.array([jl.lnlike(np.concatenate([[h], jl.fid_vec()[1:]]), D) for h in hg])
    p = np.exp(ll - ll.max())
    mu = np.sum(hg * p) / p.sum()
    sd = np.sqrt(np.sum((hg - mu) ** 2 * p) / p.sum())
    want = 0.73 * np.hypot(frac, cosmo.gamma(np.array([z0]))[0] * 0.001)
    assert sd == pytest.approx(want, rel=0.06)


def test_profile_pull_equals_pull_for_a_gaussian() -> None:
    """(D5 2a, 2b) on a Gaussian ln posterior the profile pull is the marginal pull."""
    M = np.array([[900.0, -150.0, 20.0], [-150.0, 60.0, 5.0], [20.0, 5.0, 40.0]])
    h_map = 0.61
    d = np.array([0.73 - h_map])
    y = -np.linalg.solve(M[1:, 1:], M[1:, 0] * d[0])  # the profile's nuisance shift
    v = np.concatenate([d, y])
    drop = 0.5 * v @ M @ v
    want = (h_map - 0.73) / np.sqrt(np.linalg.inv(M)[0, 0])
    assert p_lr(h_map, 0.0, -drop) == pytest.approx(want)
    assert p_lr(0.73, 0.0, 0.0) == 0.0
    assert p_lr(0.8, 0.0, 1.0) == 0.0  # profile above the MAP is flagged, never imaginary


def test_grid_factors_and_bounds() -> None:
    ev = _events()
    D = jl.Data(ev=ev, dhat=ev.dL, fld=None, cal=_cal(), scen=g.base_scenario("glade"))
    g.set_grid(D, 2)
    assert (D.nz, D.width) == (321, 2.0)
    assert not g.at_bound(jl.fid_vec())
    edge = jl.fid_vec()
    edge[0] = jl.H_LO
    assert g.at_bound(edge)


def test_words_first_match_wins() -> None:
    assert gr.precision_word(False, 0.001, 1.0) == "UNDEFINED"
    assert gr.precision_word(True, 0.0221, 1.0) == "DOES NOT BUY"
    assert gr.precision_word(True, 0.002, 1.30) == "DOES NOT BUY"
    assert gr.precision_word(True, 0.022, 1.29) == "BUYS PRECISION"
    ok = {
        "grid_ok": True,
        "bit_ok": True,
        "map_success": True,
        "map_at_bound": False,
        "map_agree": True,
        "posdef": True,
        "P": -1.0,
        "P_LR": -1.1,
        "band_share": 1 / 32,
    }
    assert gr.calibration_word(ok)[0] == "CALIBRATED ON THIS TABLE"
    assert gr.calibration_word({**ok, "P": -4.0, "P_LR": -3.5})[0].startswith("NOT CALIBRATED")
    for bad in (
        {"grid_ok": False},
        {"bit_ok": False},
        {"map_success": False},
        {"map_at_bound": True},
        {"map_agree": False},
        {"posdef": False},
        {"P": -3.1, "P_LR": -2.9},
        {"band_share": 2 / 32},
        {"laplace_present": False},
    ):
        assert gr.calibration_word({**ok, **bad})[0] == "UNDEFINED"
