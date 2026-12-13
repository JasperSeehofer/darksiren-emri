"""Tests for the Rank-1 round-3 joint likelihood (mission M320, addendum D3 section 4)."""

import numpy as np

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import joint_likelihood as jl


def _cal() -> ef.Calib:
    return ef.Calib(
        table="synthetic",
        kappa0=-1.3,
        sel=b.Selection(c0=float(np.log(6.0)), c1=0.3, c2=0.0, sig=0.45),
        zmax=3.0,
        pdet_edge_3=0.0,
        c_tab=np.array([0.5, 1.0, 2.0]),
        aeff_tab=np.array([1e-4, 2e-4, 3e-4]),
        snr_tab=np.array([30.0, 40.0, 50.0]),
        n_table=3,
    )


def _events(n: int = 40) -> b.Events:
    return ef.draw_events(_cal(), n, np.random.default_rng(11))


def test_gaussian_toy_laplace_ratio() -> None:
    """(D3 1a) For a Gaussian likelihood the Laplace ratio is the closed-form Fisher ratio."""
    H = np.diag([600.0, 40.0, 400.0, 1.0, 1.0])
    H[0, 1] = H[1, 0] = -150.0
    lap = jl.laplace(H, 0.73)
    M = H + jl.prior_matrix()
    want = np.sqrt(np.linalg.inv(M)[0, 0]) * np.sqrt(H[0, 0])
    assert abs(lap["R_Lap"] - want) < 1e-12
    assert lap["covers"] == 1.0


def test_laplace_not_posdef_is_inf() -> None:
    H = np.diag([600.0, 40.0, 400.0, 1.0, 1.0])
    H[0, 1] = H[1, 0] = -400.0  # (h, kappa) block indefinite even with the prior
    assert jl.laplace(H, 0.73)["R_Lap"] == float("inf")


def test_vanishing_nuisance_prior_gives_one() -> None:
    """(D3 1b) prior widths -> 0: R_Lap -> 1."""
    H = np.diag([600.0, 40.0, 400.0, 1.0, 1.0])
    H[0, 1] = H[1, 0] = -150.0
    lap = jl.laplace(H, 0.73, sigma_kappa=1e-6)
    assert abs(lap["R_Lap"] - 1) < 1e-3


def test_field_draw_bit_identical_to_build_comb() -> None:
    ev = _events()
    zg = ef.event_zgrid_r2(ev, 3.0)
    gl = b.make_scenarios(b._COSMO_FID)[0]
    C_ref, _, _ = b.build_comb(ev, zg, gl, b._COSMO_FID, np.random.default_rng(4), 3.0)
    fld = jl.field_draw(ev, zg, gl, b._COSMO_FID, np.random.default_rng(4), 3.0)
    assert np.array_equal(fld.C_build, C_ref)
    assert np.allclose(fld.C_exact(zg), C_ref, rtol=1e-12, atol=1e-12)
    fld.prepare()
    Ci = fld.C_interp(zg)
    assert np.max(np.abs(np.log(Ci) - np.log(C_ref))) < 1e-3
    far = zg + 5.0  # outside every window
    assert np.all(fld.C_interp(far) == 1.0) and np.all(fld.C_exact(far) == 1.0)


def test_data_grid_centre_and_clip() -> None:
    ev = _events()
    tiny = ev.sig_dL * 1e-6
    zg = jl.data_grid(ev.dL, tiny, b.FID["h"], 3.0)
    mid = zg[:, zg.shape[1] // 2]
    ok = ev.z * 0.99 > 1e-3
    assert np.allclose(mid[ok], ev.z[ok], rtol=1e-6, atol=1e-6)
    zg2 = jl.data_grid(ev.dL, ev.sig_dL, 0.3, 3.0)
    assert zg2.min() >= 1e-3 and zg2.max() <= 3.0


def test_prior_and_bounds() -> None:
    f = jl.fid_vec()
    assert jl.lnprior(f) == 0.0
    x = f.copy()
    x[0] = 1.5
    assert jl.lnprior(x) == -np.inf
    x = f.copy()
    x[1] = 0.5
    assert abs(jl.lnprior(x) + 0.5) < 1e-12
    x = f.copy()
    x[4] = 0.04
    assert jl.lnprior(x) == -np.inf


def test_batch_and_reweight_helpers() -> None:
    rng = np.random.default_rng(1)
    chain = rng.standard_normal((4000, 16, 5)) * np.array([0.1, 0.5, 0.3, 0.5, 0.2])
    R, err = jl.batch_R(chain[:, :, 0], 0.05)
    assert abs(R - 2.0) < 0.05 and 0 < err < 0.05
    rw = jl.reweight(chain, 0.05, 1.0, 0.5)
    assert abs(rw["R"] - R) < 1e-9 and rw["ess"] > 60000


def test_contrast_cache_is_bit_identical() -> None:
    ev = _events()
    zg1 = ef.event_zgrid_r2(ev, 3.0)
    gl = b.make_scenarios(b._COSMO_FID)[0]
    fld = jl.field_draw(ev, zg1, gl, b._COSMO_FID, np.random.default_rng(4), 3.0)
    D = jl.Data(ev=ev, dhat=ev.dL, fld=fld, cal=_cal(), scen=gl, exact_C=True)
    th = jl.fid_vec()
    l1 = jl.lnlike(th, D)
    th2 = th.copy()
    th2[2] += 0.1  # same h: cache hit
    l2 = jl.lnlike(th2, D)
    D2 = jl.Data(ev=ev, dhat=ev.dL, fld=fld, cal=_cal(), scen=gl, exact_C=True)
    assert D.n_c_hits == 1
    assert l1 == jl.lnlike(th, D2) and l2 == jl.lnlike(th2, D2)
