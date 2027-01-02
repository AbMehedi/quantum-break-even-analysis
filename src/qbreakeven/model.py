"""Energy, break-even power and carbon. Same facility overhead on both sides, so PUE cancels."""
from datetime import timedelta
from functools import lru_cache
from typing import NamedTuple


class Machine(NamedTuple):
    physical_qubits: int
    hours: float
    distance: int


@lru_cache(maxsize=None)
def surface_code(toffoli: float, logical_qubits: int, error_rate: float, factories: int = 4) -> Machine:
    """Physical qubits and runtime: 1 us cycle, 10% failure budget (Lee et al. 2021). OpenFermion fixes 4 factories; the search below is the same."""
    from openfermion.resource_estimates.surface_code_compilation import physical_costing as pc

    if factories == 4:
        cost, params = pc.cost_estimator(logical_qubits, toffoli, error_rate)
    else:
        options = [pc.AlgorithmParameters(physical_error_rate=error_rate, surface_code_cycle_time=timedelta(microseconds=1),
                                          logical_data_qubit_distance=d, magic_state_factory=f, toffoli_count=toffoli,
                                          max_allocated_logical_qubits=logical_qubits, factory_count=factories, routing_overhead_proportion=0.5)
                   for f in pc.iter_known_factories(physical_error_rate=error_rate) for d in range(7, 35, 2)]
        fits = [(c, o) for o in options if (c := o.estimate_cost()).algorithm_failure_probability <= 0.1]
        cost, params = min(fits, key=lambda x: x[0].physical_qubit_count * x[0].duration, default=(None, None))
    if cost is None:
        raise ValueError(f"No layout meets the failure budget at error rate {error_rate}")
    return Machine(cost.physical_qubit_count, cost.duration.total_seconds() / 3600, params.logical_data_qubit_distance)


def full_run(qpe_toffoli: float, logical_qubits: int, error_rate: float, prep_toffoli: float = 0, stretch: float = 1, factories: int = 4) -> Machine:
    """One run including state preparation. `stretch` lengthens phase estimation for a confidence interval."""
    return surface_code(qpe_toffoli * stretch + prep_toffoli, logical_qubits, error_rate, factories)


def classical_kwh(entry: dict, watts_per_core: tuple[float, float]) -> tuple[float, float]:
    """Low and high energy. An entry's own watts_per_core replaces the general range."""
    if "node_hours" in entry:
        work, watts = entry["node_hours"], entry["watts_per_node"]
    else:
        work, watts = entry["core_hours"], entry.get("watts_per_core", watts_per_core)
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
