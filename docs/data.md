# Data and evidence

All inputs live in `configs/inputs.yaml`. This page explains them and says how far each was checked. Last evidence check: 1 January 2027.

**Status:** *verified* = found in the original paper or recomputed here. *Secondary* = taken from another source, or a stand-in. *Assumed* = our choice.

## Classical cost

| Case | Value | Status | Evidence |
| --- | --- | --- | --- |
| P450, DMRG | 4,570 to 36,564 core-hours | Verified | Goings et al., Table 2. These are **projections**, not finished runs. The paper says more may be needed |
| P450, selected CI | 24,471 to 71,138 core-hours | Verified | Koh et al., Fig. 3 table. Extrapolated to the error target |
| FeMoco, selected CI | 578,900 to 9,727,000 core-hours | Verified | Koh et al., Fig. 3 table. Extrapolated |
| FeMoco, neural net + AFQMC | 1,280 nodes for 1.75 hours | Secondary | Cited by Koh et al. The original paper has not been read |
| FeMoco, DMRG | 4.08 billion core-hours | Secondary | Projection quoted by Koh et al. The original paper has not been read |

### How finished is each classical cost?

| Label | Meaning | Everyday example | Where it applies |
| --- | --- | --- | --- |
| **Projected** | Estimated without completing the full run | You time one wall, then estimate painting the whole house | P450 DMRG, FeMoco DMRG |
| **Extrapolated** | Real smaller runs, with their trend extended to the target | You run 1, 2 and 5 km, then predict your marathon time | P450 and FeMoco selected CI |
| **Finished, error not strictly bounded** | The run was completed, but nothing guarantees a maximum error | A scale that is usually close, with no stated tolerance | FeMoco AFQMC |

Extrapolation is one way to make a projection, so the first two overlap. Neither is a finished run at the target accuracy of 1.6 mHa.

**Why the AFQMC error is not bounded.** AFQMC uses random sampling, which gives two kinds of error. The random part can be estimated and shrinks with more samples. The other part, called bias, comes from an approximation that keeps the method stable. More samples do not remove it, and its size is not known for certain.

**Effect on the result.** If the true classical cost is higher than the estimate, the quantum target gets easier. If it is lower, the target gets harder.

**Known dispute.** Koh et al. found energies 31.8 and 22.1 mHa below the published P450 DMRG values for two smaller active spaces (D and E), and their own DMRG agreed. The target is 1.6 mHa, so the older DMRG results may not have reached the true answer.

## Classical power

| Input | Value | Status | Evidence |
| --- | --- | --- | --- |
| Watts per core, low | 3.7 W | Secondary | [SPEC result](https://www.spec.org/power_ssj2008/results/res2021q1/power_ssj2008-20210221-01064.html): 468 W for 128 cores. Same processors and memory as the Argonne cluster used by Koh et al. |
| Watts per core, high | 7.7 W | Secondary | [SPEC result](https://www.spec.org/power_ssj2008/results/res2019q2/power_ssj2008-20190409-00952.html): 432 W for 56 cores. **Stand-in**: Goings et al. do not name their hardware |
| Watts per node (AFQMC) | 1,100 to 1,860 W | Secondary | High end: TOP500 system power divided by node count. Low end: assumed 60% |

SPEC runs a Java workload, so chemistry codes may draw more.

## Quantum gate counts

| Case | Toffoli gates | Logical qubits | Status | Evidence |
| --- | --- | --- | --- | --- |
| P450, THC | 7.8 billion | 1,434 | Verified | Goings et al.; all 447 rows recomputed |
| P450, BLISS-THC | 1.7 billion | 999 | Verified | Caesura et al., Table II |
| FeMoco, THC | 32 billion | 2,196 | Verified | Lee et al. |
| FeMoco, BLISS-THC | 4.3 billion | 1,512 | Verified | Caesura et al., Table VII |
| FeMoco, DFTHC+SA | 1.0 billion | 1,459 | Verified, **not in the model yet** | Low et al., Table I |

## Power per physical qubit

This is the most important input and the least certain.

| Estimate | Value | Status | What it means |
| --- | --- | --- | --- |
| Optimised future design | 1 to 2 mW | Verified | Fellous-Asiani et al. Assumes electronics beyond today's best and near-ideal cooling |
| Same design, today's best electronics | 15 to 30 mW | Verified, **not in the model yet** | From the same paper |
| Scaled from today's machines | 6 W | Verified | Parker and Vermeer give 6.25 W and call it "extremely rough" |
| Conservative case | 12 W | Secondary | No source in the paper we took it from. Cordier et al. support the size: about 13 W per qubit in their surface-code case |

!!! warning "Correction, 1 January 2027"
    The optimised design was entered as 1 to 22 mW. The paper says 1 to 2 mW. Results before this date overstated the high end of quantum energy for that design by 11 times.

## Carbon

| Input | Value | Status | Evidence |
| --- | --- | --- | --- |
| Grid intensity | 20 to 736 g CO2e/kWh | Secondary | Schilter et al. The full text still needs a manual check. [National averages for 2025](https://ourworldindata.org/grapher/carbon-intensity-electricity) are about 28 for Norway, 458 for the world and 699 for South Africa |
| Quantum computer, five-year total | About 583 t CO2e | Verified, not in the model yet | Cordier et al., for 100 logical qubits in Quebec. Over 75% is not from electricity use |

## The P450 dataset

| | |
| --- | --- |
| Source | [Zenodo 5941130](https://zenodo.org/record/5941130), licence CC-BY-4.0 |
| Get it | `make data` (570 MB download, 809 MB unpacked) |
| Integrity | MD5 checksum tested on every download |
| Contents | Geometries, Hamiltonians, DMRG and CCSD(T) inputs, quantum cost tables |
| Molecules | Four: `oxo`, `water`, `pyridine`, `no_ligand` |
| We use | 36 THC cost tables with 447 rows: 180 oxo, 126 no ligand, 86 water, 55 pyridine |

Cheapest row per active space for the `oxo` molecule, with a factorisation error of at most 1 mHa:

| Space | A | B | C | D | E | F | G | X |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Orbitals | 5 | 8 | 15 | 23 | 31 | 41 | 43 | 58 |
| Toffoli gates, millions | 6.7 | 38 | 190 | 580 | 1,300 | 2,400 | 2,500 | 7,000 |
| Logical qubits | 224 | 295 | 459 | 643 | 825 | 1,052 | 1,091 | 1,429 |

**Preparation:** `p450.py` reads the text tables and does not change the raw files. **Checks:** row count, exact qubit counts, and gate counts within 5%. **Privacy:** the data describe molecules only; no personal data.

## Adding or changing an input

1. Find the number in the original paper, not in a summary.
2. Add value, unit, status and source, including the table or section.
3. Write exponents with a sign, such as `4.08e+9`. Without it, YAML reads text.
4. Run `make results` and `make test`, and explain any changed result in the pull request.
