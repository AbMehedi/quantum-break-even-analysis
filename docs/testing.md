# Testing and validation

Run everything with `make test`. It takes about 15 seconds.

## Test environment

| | |
| --- | --- |
| Image | Python 3.11 on Debian, libraries from `requirements.lock` |
| Tested on | Linux x86-64 laptop, 16 threads, 14 GB memory |
| Threads | Fixed at 4 |
| Sampling | 100,000 for the chance of advantage; 4,096 base samples for the ranking; seed 42 |

## Does the model match published results?

| Check | Published | Ours | Automated |
| --- | --- | --- | --- |
| P450, THC, 0.1% error | 4,624,440 qubits, 73 h | 4,624,440 qubits, 73.1 h | Yes |
| P450, THC, 0.001% error | About 500,000 qubits, 25 h | 503,000 qubits, 24.4 h | Yes |
| P450 cost tables, 447 rows | Goings et al. | Qubits exact, gates within 5% | Yes |
| FeMoco, DFTHC+SA, 0.1% error | 4.5 million qubits, 8.6 h | 4.38 million qubits, 8.7 h | Yes |

The last row is useful because it comes from a different group and was not used to build the model.

## Automated tests

| Test | What it protects |
| --- | --- |
| `test_reproduces_goings_p450` (2 cases) | Surface-code model |
| `test_break_even_power_makes_energies_equal` | Break-even formula |
| `test_classical_energy_and_carbon` | Unit conversions |
| `test_openfermion_reproduces_published_p450_tables` | Dataset reader and gate counts |
| `test_matches_low_et_al_femoco` | Surface-code model, against a second group |
| `test_entry_watts_replace_the_general_range` | Each paper's own power is used |
| `test_zhai_dmrg_matches_hand_calculation` | The FeMoco DMRG cost, summed from the published table |
| `test_class_c_is_never_a_baseline` | Bounds cannot become headlines |
| `test_bad_classical_input_is_rejected` (5 cases) | Missing or wrong classical inputs |
| `test_factory_search_matches_openfermion` | The factory option agrees with OpenFermion at four factories |
| `test_confidence_stretch_reproduces_berry_total` | The 1.71 factor returns the published FeMoco total |
| `test_preparation_adds_run_time` | State preparation lengthens the run |
| `test_breakeven_rows_match_hand_calculation` | The results table |
| `test_sampled_target_matches_full_run` (2 cases) | Sampling gives the same target as the direct formula |
| `test_slow_decoding_sets_the_run_time` | Decoding delay, against a hand calculation |
| `test_chance_counts_samples_above_the_hardware_power` | The chance formula and the distribution shapes |
| `test_layout_grid_is_close_to_the_exact_model` | The machine-layout shortcut stays within 8% |
| `test_ladder_inputs_match_the_dataset` | The copied P450 gate counts match the dataset |
| `tests/smoke/` (4 tests) | Libraries install and give known answers |

**Latest result:** 28 of 28 passed on 3 January 2027.

**Notebooks outside Docker:** both ran without errors on Linux with Python 3.11, 3.13 and 3.14 on 3 January 2027, and every table matched. After every push to `main`, [a GitHub check](https://github.com/AbMehedi/quantum-break-even-analysis/actions/workflows/notebooks.yml) runs them on Windows, macOS and Linux. Google Colab has not been tested.

## Not tested yet

- The input file, except the classical costs: missing or wrong fields are not caught.
- The full pipeline from inputs to results page.
- The ranking of inputs and the look of the figures.

These gaps are covered by tasks T1, T2 and T5 in the [Roadmap](roadmap.md).
