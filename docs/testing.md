# Testing and validation

Run everything with `make test`. It takes about 15 seconds.

## Test environment

| | |
| --- | --- |
| Image | Python 3.11 on Debian, libraries from `requirements.lock` |
| Tested on | Linux x86-64 laptop, 16 threads, 14 GB memory |
| Threads | Fixed at 4 |
| Sensitivity run | 4,096 base samples, seed 42 |

## Does the model match published results?

| Check | Published | Ours | Automated |
| --- | --- | --- | --- |
| P450, THC, 0.1% error | 4,624,440 qubits, 73 h | 4,624,440 qubits, 73.1 h | Yes |
| P450, THC, 0.001% error | About 500,000 qubits, 25 h | 503,000 qubits, 24.4 h | Yes |
| P450 cost tables, 447 rows | Goings et al. | Qubits exact, gates within 5% | Yes |
| FeMoco, DFTHC+SA, 0.1% error | 4.5 million qubits, 8.6 h | 4.38 million qubits, 8.7 h | Not yet (T3) |

The last row is useful because it comes from a different group and was not used to build the model.

## Automated tests

| Test | What it protects |
| --- | --- |
| `test_reproduces_goings_p450` (2 cases) | Surface-code model |
| `test_break_even_power_makes_energies_equal` | Break-even formula |
| `test_classical_energy_and_carbon` | Unit conversions |
| `test_openfermion_reproduces_published_p450_tables` | Dataset reader and gate counts |
| `tests/smoke/` (4 tests) | Libraries install and give known answers |

**Latest result:** 9 of 9 passed on 1 January 2027.

## Not tested yet

- The input file: missing or wrong fields are not caught.
- The full pipeline from inputs to results page.
- The sensitivity ranking and the figures.

These gaps are covered by tasks T1, T2 and T5 in the [Roadmap](roadmap.md).
