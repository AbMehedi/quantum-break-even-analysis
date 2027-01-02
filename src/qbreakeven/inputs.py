"""Load configs/inputs.yaml and check the classical baselines."""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parents[2] / "configs" / "inputs.yaml"  # found from any working directory
ACCURACY = {"A": "reaches 1.6 mHa, full cost known", "B": "near, extrapolated or projected to 1.6 mHa",
            "C": "misses the target, error unknown, or only part of the cost"}
REQUIRED = ("id", "system", "label", "accuracy", "error", "scope", "convergence", "status", "source")


def check_classical(entry: dict) -> dict:
    name = entry.get("id", entry)
    if missing := [k for k in REQUIRED if not entry.get(k)]:
        raise ValueError(f"Classical input {name}: missing {', '.join(missing)}")
    if entry["accuracy"] not in ACCURACY:
        raise ValueError(f"Classical input {name}: accuracy must be A, B or C, not {entry['accuracy']!r}")
    if ("core_hours" in entry) == ("node_hours" in entry):
        raise ValueError(f"Classical input {name}: give either core_hours or node_hours")
    if "node_hours" in entry and "watts_per_node" not in entry:
        raise ValueError(f"Classical input {name}: node_hours needs watts_per_node")
    for k in ("core_hours", "node_hours", "watts_per_core", "watts_per_node"):
        if k in entry and not 0 < entry[k][0] <= entry[k][1]:
            raise ValueError(f"Classical input {name}: {k} must be [low, high] and positive")
    return entry


def load(path: str | Path = INPUTS) -> dict:
    cfg = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    for entry in cfg["classical"]:
        check_classical(entry)
    return cfg


def baselines(cfg: dict, system: str | None = None) -> list[dict]:
    """Entries that may support a headline: accuracy class A or B."""
    return [c for c in cfg["classical"] if c["accuracy"] in "AB" and system in (None, c["system"])]


def bounds_only(cfg: dict) -> list[dict]:
    return [c for c in cfg["classical"] if c["accuracy"] == "C"]
