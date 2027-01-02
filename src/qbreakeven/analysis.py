"""Result tables built from the inputs. Each function returns a list of rows; nothing here reads or writes files."""
from . import inputs, model

RATES = (1e-3, 1e-4, 1e-5)


def energies(cfg: dict) -> dict:
    """Low and high kWh for each classical entry."""
    return {c["id"]: model.classical_kwh(c, cfg["watts_per_core"]["range"]) for c in cfg["classical"]}


def power(cfg: dict) -> dict:
    """Published watts per physical qubit, by id."""
    return {q["id"]: q["watts"] for q in cfg["qubit_power"]}


def machines(cfg: dict) -> dict:
    """Machine size and run time for (system, algorithm, qubit error rate)."""
    return {(q["system"], q["label"], p): model.surface_code(q["toffoli"], q["logical_qubits"], p) for q in cfg["quantum"] for p in RATES}


def machine_rows(cfg: dict) -> list[dict]:
    return [dict(system=s, method=a, error_rate=p, physical_qubits=m.physical_qubits, hours=round(m.hours, 2), distance=m.distance)
            for (s, a, p), m in machines(cfg).items()]


def breakeven(cfg: dict) -> list[dict]:
    """Break-even power for each baseline, with BLISS-THC and one run."""
    kwh, get = energies(cfg), machines(cfg)
    return [dict(system=c["system"], classical=c["label"], convergence=c["convergence"], error_rate=p,
                 low_mw=model.breakeven_mw_per_qubit(kwh[c["id"]][0], get[c["system"], "BLISS-THC", p]),
                 high_mw=model.breakeven_mw_per_qubit(kwh[c["id"]][1], get[c["system"], "BLISS-THC", p]))
            for c in inputs.baselines(cfg) for p in RATES]


def energy(cfg: dict) -> list[dict]:
    """Energy per answer on both sides. Quantum: BLISS-THC at 0.1% qubit error, one run."""
    kwh, get, w, rows = energies(cfg), machines(cfg), power(cfg), []
    for s in ("P450", "FeMoco"):
        rows += [dict(system=s, method=c["label"], side="classical", low_kwh=kwh[c["id"]][0], high_kwh=kwh[c["id"]][1]) for c in inputs.baselines(cfg, s)]
        for name, lo, hi in (("Quantum, optimised design", *w["optimised"]), ("Quantum, 6 to 12 W per qubit", w["rand"][0], w["high"][0])):
            m = get[s, "BLISS-THC", 1e-3]
            rows.append(dict(system=s, method=name, side="quantum", low_kwh=model.quantum_kwh(m, lo), high_kwh=model.quantum_kwh(m, hi)))
    return rows


def ladder(cfg: dict) -> list[dict]:
    """Break-even power against P450 active-space size."""
    lo, hi = cfg["watts_per_core"]["range"]
    rows = []
    for space, seconds in cfg["p450_ladder_cpu_seconds"]["values"].items():
        orbitals, toffoli, logical_qubits = cfg["p450_ladder_quantum"]["values"][space]
        for p in RATES:
            m = model.surface_code(toffoli, logical_qubits, p)
            rows.append(dict(space=space, orbitals=orbitals, error_rate=p, toffoli=float(toffoli), physical_qubits=m.physical_qubits, hours=round(m.hours, 2),
                             breakeven_mw=model.breakeven_mw_per_qubit(seconds / 3600 * (lo * hi) ** .5 / 1e3, m)))
    return rows
