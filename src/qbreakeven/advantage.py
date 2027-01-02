"""Question 2: how often does quantum use less energy, at each level of hardware power?

Quantum uses less energy when the machine runs below the break-even power. So the share of sampled break-even powers
above p is the chance of advantage at p. Hardware power is the axis, never an assumption.
"""
import numpy as np

from . import analysis, inputs, model

ALGORITHMS = ("BLISS-THC", "DFTHC+SA")
NAMES = {"core": "Classical core-hours", "watts": "Classical watts", "prep": "State preparation", "stretch": "Confidence stretch",
         "factories": "Magic-state factories", "cycle": "Cycle time", "reaction": "Decoding and reaction time"}


def log_even(u, lo, hi):
    """Every factor equally likely."""
    return lo * (hi / lo) ** u


def log_peaked(u, lo, hi):
    """Middle of the range most likely (triangular in the logarithm)."""
    return log_even(np.where(u < .5, np.sqrt(u / 2), 1 - np.sqrt((1 - u) / 2)), lo, hi)


def even(u, lo, hi):
    """Every value equally likely."""
    return lo + (hi - lo) * u


SHAPES = {"log-even": log_even, "log-peaked": log_peaked, "even": even}


def baselines(cfg: dict, system: str) -> list[dict]:
    return [c for c in inputs.baselines(cfg, system) if not c.get("superseded")]


def targets(cfg: dict, classical: dict, algorithm: str, error_rate: float, u: dict, shape=log_even) -> np.ndarray:
    """Break-even power in mW per physical qubit. `u` holds numbers from 0 (low end) to 1 (high end) for each name in NAMES."""
    a, sp, system = cfg["advantage"], cfg["state_preparation"], classical["system"]
    q = next(q for q in cfg["quantum"] if (q["system"], q["label"]) == (system, algorithm))
    unit, watt = ("node_hours", "watts_per_node") if "node_hours" in classical else ("core_hours", "watts_per_core")
    kwh = shape(u["core"], *classical[unit]) * shape(u["watts"], *classical.get(watt, cfg["watts_per_core"]["range"])) / 1e3

    toffoli = np.full(len(u["core"]), float(q["toffoli"]))
    if system == sp["system"]:  # no preparation cost was found for P450
        toffoli = toffoli * shape(u["stretch"], 1, sp["confidence_stretch"]) + shape(u["prep"], *sp["toffoli"])
    lo, hi = a["factories"]
    factories = np.minimum(lo + np.floor(u["factories"] * (hi - lo + 1)), hi).astype(int)

    # Machine layout at the nearest of 24 gate counts; run time then scales with the exact gate count
    grid = np.geomspace(toffoli.min(), toffoli.max(), 24) if np.ptp(toffoli) else toffoli[:1]
    near = np.abs(np.log(toffoli[:, None] / grid)).argmin(1)
    qubits, us = np.empty(len(toffoli)), np.empty(len(toffoli))
    for f, g in set(zip(factories.tolist(), near.tolist())):
        m, pick = model.surface_code(float(grid[g]), q["logical_qubits"], error_rate, f), (factories == f) & (near == g)
        qubits[pick], us[pick] = m.physical_qubits, m.hours * 3.6e9 / grid[g]
    # Toffoli gates run one after another, so each takes at least one decoding-and-reaction time
    us = np.maximum(us * shape(u["cycle"], *a["cycle_us"]), shape(u["reaction"], *a["reaction_us"]))
    return kwh / (a["runs"] * qubits * us * toffoli / 3.6e9) * 1e6


def draws(cfg: dict) -> dict:
    a = cfg["advantage"]
    r = np.random.default_rng(a["seed"]).random((len(NAMES), a["samples"]))
    return dict(zip(NAMES, r))


def cases(cfg: dict) -> list[tuple]:
    """One case per choice of classical method, algorithm and error rate. Choices are never averaged."""
    return [(s, c, alg, p) for s in ("P450", "FeMoco") for c in baselines(cfg, s) for alg in ALGORITHMS for p in cfg["advantage"]["error_rates"]]


def sample(cfg: dict, shape: str = "log-even") -> dict:
    u = draws(cfg)
    return {(s, c["label"], alg, p): targets(cfg, c, alg, p, u, SHAPES[shape]) for s, c, alg, p in cases(cfg)}


def chance(target: np.ndarray, power_mw) -> np.ndarray:
    """Share of samples in which quantum uses less energy at each hardware power."""
    return 1 - np.searchsorted(np.sort(target), power_mw, side="right") / len(target)


def curves(samples: dict, points: int = 200) -> list[dict]:
    grid = np.geomspace(.1, 1e5, points)
    return [dict(system=s, classical=c, algorithm=a, error_rate=p, power_mw=x, chance=y)
            for (s, c, a, p), t in samples.items() for x, y in zip(grid, chance(t, grid))]


def summary(samples: dict) -> list[dict]:
    """Hardware power at which 95%, 50% and 5% of samples favour quantum."""
    return [dict(system=s, classical=c, algorithm=a, error_rate=p, **dict(zip(("p95_mw", "p50_mw", "p05_mw"), np.quantile(t, (.05, .5, .95)))))
            for (s, c, a, p), t in samples.items()]


def verdict(lo: float, hi: float) -> str:
    return "quantum" if lo >= .95 else "classical" if hi <= .05 else "undecided"


def hardware(cfg: dict, by_shape: dict) -> list[dict]:
    """Chance across each published hardware range, and whether the verdict survives a change of distribution shape."""
    rows, main = [], by_shape["log-even"]
    for key, t in main.items():
        for h in cfg["advantage"]["hardware"]:
            at = {n: sorted(chance(s[key], np.array(h["mw"], float))) for n, s in by_shape.items()}
            found = {verdict(*x) for x in at.values()}
            rows.append(dict(zip(("system", "classical", "algorithm", "error_rate"), key)) | dict(hardware=h["label"], chance_low=at["log-even"][0], chance_high=at["log-even"][1],
                        verdict=found.pop() if len(found) == 1 else "undecided"))
    return rows


def ranking(cfg: dict, system: str) -> list[dict]:
    """Total Sobol indices of log10(break-even power). Here only, the choices count as inputs with equal weight."""
    from SALib import ProblemSpec

    methods, rates = baselines(cfg, system), cfg["advantage"]["error_rates"]
    names = [k for k in NAMES if system == cfg["state_preparation"]["system"] or k not in ("prep", "stretch")]
    choices = {"Quantum algorithm": ALGORITHMS, "Qubit error rate": rates} | ({"Classical method": methods} if len(methods) > 1 else {})
    labels = [NAMES[k] for k in names] + list(choices)
    sp = ProblemSpec({"names": labels, "bounds": [[0, 1]] * len(labels)})
    sp.sample_sobol(4096, seed=cfg["advantage"]["seed"])
    X, n = sp.samples, len(names)
    u = {k: X[:, names.index(k)] if k in names else np.zeros(len(X)) for k in NAMES}
    idx = [np.minimum((X[:, n + i] * len(v)).astype(int), len(v) - 1) for i, v in enumerate(choices.values())]
    if len(methods) == 1: idx.append(np.zeros(len(X), int))
    out = np.empty(len(X))
    for i, alg in enumerate(ALGORITHMS):
        for j, p in enumerate(rates):
            for k, c in enumerate(methods):
                pick = (idx[0] == i) & (idx[1] == j) & (idx[2] == k)
                out[pick] = np.log10(targets(cfg, c, alg, p, {n: v[pick] for n, v in u.items()}))
    sp.set_results(out); sp.analyze_sobol(seed=cfg["advantage"]["seed"])
    a = sp.analysis
    return sorted((dict(system=system, input=n, total_index=round(float(v), 4), confidence=round(float(e), 4)) for n, v, e in zip(labels, a["ST"], a["ST_conf"])),
                  key=lambda r: -r["total_index"])
