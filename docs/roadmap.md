# Roadmap

## Status

| Stage | State |
| --- | --- |
| 1. Energy and carbon model | Done |
| 2. Make it defensible | **In progress** |
| 3. Paper and release | Not started |

## Coding tasks

Work in this order. T1 and T2 come first because later tasks add inputs and calculations.

| Task | What to build | Done when |
| --- | --- | --- |
| **T1. Input loader** (mostly done: classical entries are checked) | `inputs.py`: load the YAML, check it, look entries up by `id` | A missing source, unit or value gives a clear error. Results do not change |
| **T2. Split the script** (mostly done: `report.py` remains) | `analysis.py`, `plots.py`, `report.py`, plus a full-pipeline test | CSV files are identical before and after |
| **T3. New inputs** | DFTHC+SA algorithm, and the 15 to 30 mW hardware case | The model matches Low et al. (4.5 million qubits, 8.6 h) within 5% |
| **T4. Carbon on two grids** | Separate grid for each machine, and carbon break-even | Same grid gives the energy result; a hand-calculated example passes |
| **T5. Better sensitivity** (done) | FeMoco, cycle time, and limits read from the input file | Both rankings come from the input file alone |
| **T6. Manufacturing carbon** | Separate range for both sides, starting from Cordier et al. | Shown as its own line, never merged into the total |

## Evidence tasks

- [ ] Read the original FeMoco AFQMC paper (Shang et al., SC26, pp. 39–50): power and error.
- [x] Read the original FeMoco DMRG paper behind the 4.08 billion core-hours (Zhai et al. 2026).
- [ ] Find the run time of a converged P450 calculation on GPUs.
- [ ] Update the study guide and the paper to the 2 January 2027 numbers.
- [ ] Check 20 to 736 g CO2e/kWh in Schilter et al., or replace it with Ember national data.
- [ ] Ask Goings et al. which hardware they used, and whether "CPU time" counts cores or threads.
- [ ] Find a second full-machine power estimate for surface-code qubits.
- [x] Find a published P450 gate count for DFTHC+SA (Low et al., Table V).
- [ ] Find a state-preparation cost for P450.

**Before stage 3:** every input is verified or clearly labelled, and every conclusion holds across its range or is called undecided.

## Risks

| Risk | Response |
| --- | --- |
| Someone publishes the energy version first | Post a preprint early; carbon and the FeMoco comparison set this work apart |
| "You only multiplied price by watts" | Lead with the consistent model, carbon and the sensitivity ranking |
| Classical methods improve | Inputs are dated, so the analysis can be rerun |
| Little data on quantum manufacturing | Report it separately with a wide range |

## Later ideas

- GPU-based DMRG as another classical baseline.
- Other qubit types, once power data exist.
- More molecules, once matched classical and quantum costs exist.

## Decisions

| Date | Decision |
| --- | --- |
| 31 Dec 2026 | Published data only. No power measurements, no scaling law, no battery or catalyst cases |
| 1 Jan 2027 | Documentation rewritten to match that scope. Older versions are kept locally in `archive/`, not in Git |
