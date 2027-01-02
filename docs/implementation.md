# Implementation

## Tools

| Tool | Used for |
| --- | --- |
| Python 3.11 | All code |
| OpenFermion 1.8.1 | Gate counts and surface-code cost |
| SALib 1.6.0 | Sensitivity analysis |
| NumPy, PyYAML, Matplotlib | Arrays, inputs, figures |
| pytest | Tests |
| JupyterLab, nbconvert | Notebook |
| Docker, Make, Zensical | Environment, commands, this site |

PySCF, block2 and nvidia-ml-py are also installed. They belonged to the dropped measurement plan and only the library checks use PySCF and block2.

## Folders

```text
configs/inputs.yaml     every input value, with source and status
src/qbreakeven/
  inputs.py             loads and checks the inputs, sorts baselines by accuracy
  model.py              formulas
  p450.py               reads the P450 cost tables
  analysis.py           builds the table behind each results figure
  advantage.py          chance of quantum advantage and ranking of inputs
  plots.py              draws the results figures
scripts/
  fetch_data.sh         downloads and checks the dataset
  run_stage1.py         runs the analysis
notebooks/              show how each results figure is made
tests/                  model tests, and library checks in smoke/
docs/                   this site
archive/                superseded documents, local only, not in Git
results/stage1/         saved result tables
data/                   local only, not in Git
```

## Functions

**`model.py`**

| Function | Returns |
| --- | --- |
| `full_run(qpe_toffoli, logical_qubits, error_rate, prep_toffoli, stretch, factories)` | `Machine` for one run including state preparation |
| `surface_code(toffoli, logical_qubits, error_rate, factories)` | `Machine`: physical qubits, hours, code distance |
| `classical_kwh(entry, watts_per_core)` | Low and high classical energy, kWh |
| `breakeven_kw(classical_energy_kwh, qpe_hours, runs, prep_kwh)` | Break-even power of the whole machine, kW |
| `breakeven_mw_per_qubit(classical_energy_kwh, m, runs)` | Break-even power per physical qubit, mW |
| `quantum_kwh(m, watts_per_qubit, runs)` | Quantum energy, kWh |
| `carbon_kg(kwh, grid_g_per_kwh)` | Carbon, kg CO2e |

**`p450.py`**

| Function | Returns |
| --- | --- |
| `load_rows(root)` | All published THC rows |
| `recompute(row)` | Gate and qubit counts from OpenFermion |
| `cheapest(rows, max_error_mha)` | Row with the fewest gates for each molecule and space |

Example, inside `make shell`:

```python
from qbreakeven import model

m = model.surface_code(1.7e9, 999, 1e-3)       # P450 with BLISS-THC
print(m.physical_qubits, round(m.hours, 1))    # 3302240 14.8
print(model.breakeven_mw_per_qubit(263, m))    # about 5.4 mW
```

## Input format

```yaml
classical:
  - id: p450_koh                    # unique name used by the code
    system: P450
    label: "Selected CI, Koh 2026"  # shown in tables and figures
    core_hours: [24471, 71138]      # low, high
    watts_per_core: [3.7, 3.7]      # optional, the paper's own hardware
    accuracy: B                     # A, B or C, see Data and evidence
    error: "1.6 mHa, by extrapolation"
    scope: "single run, one spin state"
    convergence: extrapolated
    status: verified                # verified, secondary or assumed
    source: "arXiv:2611.34889 Fig. 3 table"
```

## Errors

| Situation | Today | Planned |
| --- | --- | --- |
| No surface-code layout works | `ValueError` with the error rate | Keep |
| Dataset missing | Two tests are skipped; the analysis does not need it | Keep |
| Download damaged | Script stops with a checksum message | Keep |
| Input incomplete or misspelt | Unclear Python error | Name the entry and the missing field |

## Known issues

| Issue | Effect | Fix |
| --- | --- | --- |
| The results page is written inside `run_stage1.py` | Its text is hard to test | T2 |
| The study-guide script contains some input values | They can drift from the input file | T3 |

Task numbers refer to the [Roadmap](roadmap.md).
