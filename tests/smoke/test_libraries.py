"""Checks from the setup guide: each scientific library installs and gives a known answer."""
import pytest


@pytest.fixture(scope="module")
def n2():
    from pyscf import gto, scf

    mol = gto.M(atom="N 0 0 0; N 0 0 1.1", basis="cc-pvdz", verbose=0)
    return scf.RHF(mol).run()


def test_pyscf_fci_matches_casscf(n2):
    from pyscf import cc, fci, mcscf, mrpt

    assert cc.CCSD(n2).run().ccsd_t() < 0
    mc = mcscf.CASSCF(n2, 6, 6).run()
    assert mrpt.NEVPT(mc).kernel() < 0
    h1, ecore = mc.get_h1eff()
    e_fci, _ = fci.direct_spin1.kernel(h1, mc.get_h2eff(), 6, (3, 3), ecore=ecore)
    assert e_fci == pytest.approx(mc.e_tot, abs=1e-6)


def test_block2_dmrg_matches_fci(n2, tmp_path):
    from pyblock2.driver.core import DMRGDriver, SymmetryTypes
    from pyscf import ao2mo, fci, mcscf

    mc = mcscf.CASCI(n2, 8, 8)
    h1, ecore = mc.get_h1eff()
    g2 = ao2mo.restore(1, mc.get_h2eff(), 8)
    e_fci, _ = fci.direct_spin1.kernel(h1, g2, 8, (4, 4), ecore=ecore)
    driver = DMRGDriver(scratch=str(tmp_path), symm_type=SymmetryTypes.SU2, n_threads=2)
    driver.initialize_system(n_sites=8, n_elec=8, spin=0)
    driver.bw.b.Random.rand_seed(1234)
    mpo = driver.get_qc_mpo(h1e=h1, g2e=g2, ecore=ecore, iprint=0)
    ket = driver.get_random_mps(tag="GS", bond_dim=100, nroots=1)
    e_dmrg = driver.dmrg(mpo, ket, n_sweeps=10, bond_dims=[100] * 10,
                         noises=[1e-5] * 4 + [0] * 6, thrds=[1e-10] * 10, iprint=0)
    assert e_dmrg == pytest.approx(e_fci, abs=1.6e-3)


def test_openfermion_reproduces_femoco_thc():
    from openfermion.resource_estimates import thc

    assert thc.HAVE_DEPS_FOR_RESOURCE_ESTIMATES
    # FeMoco (Reiher) THC parameters from Lee et al. (2021). The published 5.3e9 Toffolis
    # use a phase-estimation error of 0.001 Ha, not the 0.0016 Ha total error target.
    kw = dict(n=108, lam=306.3, dE=0.001, chi=10, beta=16, M=350)
    stps = thc.compute_cost(stps=20000, **kw)[0]
    _, toffolis, logical_qubits = thc.compute_cost(stps=stps, **kw)
    assert logical_qubits == 2142
    assert toffolis == pytest.approx(5.3e9, rel=0.02)


def test_salib_sobol_ishigami():
    from SALib import ProblemSpec
    from SALib.test_functions import Ishigami

    sp = ProblemSpec({"names": ["x1", "x2", "x3"], "bounds": [[-3.14159, 3.14159]] * 3})
    sp.sample_sobol(1024, seed=42).evaluate(Ishigami.evaluate).analyze_sobol(seed=42)
    assert sp.analysis["S1"][0] == pytest.approx(0.31, abs=0.05)
