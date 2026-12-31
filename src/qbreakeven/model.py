"""Energy, break-even power and carbon. Same facility overhead on both sides, so PUE cancels."""
from functools import lru_cache
from typing import NamedTuple


class Machine(NamedTuple):
    physical_qubits: int
    hours: float
    distance: int


@lru_cache(maxsize=None)
def surface_code(toffoli: float, logical_qubits: int, error_rate: float) -> Machine:
    """Physical qubits and runtime: 1 us cycle, 4 factories, 10% failure budget (Lee et al. 2021)."""
    from openfermion.resource_estimates.surface_code_compilation.physical_costing import cost_estimator

    cost, params = cost_estimator(logical_qubits, toffoli, error_rate)
    if cost is None:
        raise ValueError(f"No layout meets the failure budget at error rate {error_rate}")
    return Machine(cost.physical_qubit_count, cost.duration.total_seconds() / 3600, params.logical_data_qubit_distance)


def classical_kwh(entry: dict, watts_per_core: tuple[float, float]) -> tuple[float, float]:
    work, watts = (entry["node_hours"], entry["watts_per_node"]) if "node_hours" in entry else (entry["core_hours"], watts_per_core)
    return work[0] * watts[0] / 1e3, work[1] * watts[1] / 1e3


def breakeven_kw(classical_energy_kwh: float, qpe_hours: float, runs: float = 1, prep_kwh: float = 0) -> float:
    return (classical_energy_kwh - prep_kwh) / (runs * qpe_hours)


def breakeven_mw_per_qubit(classical_energy_kwh: float, m: Machine, runs: float = 1) -> float:
    """Milliwatts per physical qubit at which quantum and classical energy are equal."""
    return breakeven_kw(classical_energy_kwh, m.hours, runs) * 1e6 / m.physical_qubits


def quantum_kwh(m: Machine, watts_per_qubit: float, runs: float = 1) -> float:
    return m.physical_qubits * watts_per_qubit * m.hours * runs / 1e3


def carbon_kg(kwh: float, grid_g_per_kwh: float) -> float:
    return kwh * grid_g_per_kwh / 1e3
