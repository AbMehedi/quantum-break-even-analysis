import pytest

from qbreakeven import model, p450

needs_data = pytest.mark.skipif(not p450.ROOT.exists(), reason="run `make data` first")


@pytest.mark.parametrize("error_rate, qubits, hours", [(1e-3, 4.6e6, 73), (1e-5, 0.5e6, 25)])
def test_reproduces_goings_p450(error_rate, qubits, hours):
    m = model.surface_code(7.8e9, 1434, error_rate)
    assert m.physical_qubits == pytest.approx(qubits, rel=0.03)
    assert m.hours == pytest.approx(hours, rel=0.03)


def test_break_even_power_makes_energies_equal():
    m = model.Machine(1_000_000, 10.0, 25)
    mw = model.breakeven_mw_per_qubit(500.0, m, runs=2)
    assert mw == pytest.approx(25.0)
    assert model.quantum_kwh(m, mw / 1e3, runs=2) == pytest.approx(500.0)


def test_classical_energy_and_carbon():
    assert model.classical_kwh({"core_hours": [1000, 2000]}, (4, 10)) == (4, 20)
    assert model.classical_kwh({"node_hours": [10, 10], "watts_per_node": [500, 1000]}, (4, 10)) == (5, 10)
    assert model.carbon_kg(100, 500) == 50


@needs_data
def test_openfermion_reproduces_published_p450_tables():
    rows = p450.load_rows()
    assert len(rows) == 447
    for row in rows:
        toffoli, qubits = p450.recompute(row)
        assert qubits == row.logical_qubits, row
        assert toffoli == pytest.approx(row.toffoli, rel=0.05), row
