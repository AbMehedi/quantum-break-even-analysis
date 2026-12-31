"""Read the published THC cost tables in the Goings et al. P450 deposit (Zenodo 5941130)."""
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path("data/raw/p450_for_zenodo/molecules")
_ROW = re.compile(r"^ +(\d+) +([\d.e+-]+) +(-?[\d.]+) +([\d.]+) +([\d.e+-]+) +(\d+) *$", re.M)


@dataclass(frozen=True)
class ThcRow:
    molecule: str
    space: str
    n_orb: int
    rank: int
    error_mha: float
    lam: float
    toffoli: float
    logical_qubits: int


def load_rows(root: Path = ROOT) -> list[ThcRow]:
    rows = []
    for path in sorted(root.glob("*/resource_estimates/?/thc_factorization_*.txt")):
        text = path.read_text()
        n_orb = int(re.search(r"using CAS\(.*, (\d+)o\)", text)[1])
        molecule, space = path.parts[-4], path.parts[-2]
        for m, _, err, lam, tof, q in _ROW.findall(text):
            rows.append(ThcRow(molecule, space, n_orb, int(m), float(err), float(lam), float(tof), int(q)))
    return rows


def recompute(row: ThcRow, d_e: float = 0.001, chi: int = 10, beta: int = 20) -> tuple[int, int]:
    """Toffoli and logical-qubit counts from OpenFermion for one table row."""
    from openfermion.resource_estimates import thc

    kw = dict(n=2 * row.n_orb, lam=row.lam, dE=d_e, chi=chi, beta=beta, M=row.rank)
    step = thc.compute_cost(stps=20000, **kw)[0]
    _, toffoli, qubits = thc.compute_cost(stps=step, **kw)
    return int(toffoli), int(qubits)


def cheapest(rows: list[ThcRow], max_error_mha: float = 1.0) -> dict[tuple[str, str], ThcRow]:
    """Fewest-Toffoli row per molecule and space whose CCSD(T) error is within the limit."""
    best: dict[tuple[str, str], ThcRow] = {}
    for r in rows:
        key = (r.molecule, r.space)
        if abs(r.error_mha) <= max_error_mha and (key not in best or r.toffoli < best[key].toffoli):
            best[key] = r
    return best
