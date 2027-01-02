# Data and evidence

All inputs live in `configs/inputs.yaml`. This page explains them and says how far each was checked. Last evidence check: 2 January 2027.

**Status:** *verified* = found in the original paper or recomputed here. *Secondary* = taken from another source, or a stand-in. *Assumed* = our choice.

## Classical cost

| Case | Value | Status | Class | Evidence |
| --- | --- | --- | --- | --- |
| P450, DMRG | 4,570 to 36,564 core-hours | Verified | C | Goings et al., Table 2. These are **projections**, not finished runs. No error is given at 58 orbitals |
| P450, selected CI | 24,471 to 71,138 core-hours | Verified | B | Koh et al., Fig. 3 table. Extrapolated to the error target |
| FeMoco, selected CI | 578,900 to 9,727,000 core-hours | Verified | B | Koh et al., Fig. 3 table. Extrapolated |
| FeMoco, neural net + AFQMC | 1,280 nodes for 1.75 hours | Secondary | B | Shang et al., quoted by Koh et al. and a news report. 0.93 mHa above the reference, not a bound. Original not read |
| FeMoco, DMRG series | 2,768,994 core-hours | Verified | B | Zhai et al., Table 17. Completed runs, then extrapolated. **Best supported** |
| FeMoco, DMRG without extrapolation | 4.08 billion core-hours | Verified | B | Zhai et al. Projection, never run. Kept for comparison only |
| FeMoco, coupled-cluster series | 67,718 core-hours | Verified | C | Sum of Zhai et al., Table 18. Leaves out parts of the method |
| FeMoco, full-space coupled cluster | 894,000 core-hours | Verified | C | Zhai et al. Projection. Misses about 4 mHa |
| FeMoco, GPU DMRG | 1.7 to 1.9 node-hours | Secondary | C | Read from Menczer et al., Fig. 2. Not converged, diagonalisation only |

### Accuracy classes

Energies can be compared fairly only at the same accuracy. The target is 1.6 mHa.

| Class | Rule | Use |
| --- | --- | --- |
| **A** | Reported error at or below the target, and the full cost is known | Headline |
| **B** | Near the target, or extrapolated or projected to it | Baseline, with its label |
| **C** | Misses the target, has no reported error, or counts only part of the work | Bound only |

No method is in class A today. All FeMoco entries use the same model, 113 electrons in 76 orbitals, and all P450 entries use 63 electrons in 58 orbitals.

**No GPU value for P450.** Menczer et al. (2024) and Brower et al. (2026) ran P450 on GPUs but do not report its run time, so we give no number.

### How finished is each classical cost?

| Label | Meaning | Everyday example | Where it applies |
| --- | --- | --- | --- |
| **Projected** | Estimated without completing the full run | You time one wall, then estimate painting the whole house | P450 DMRG, FeMoco DMRG without extrapolation |
| **Extrapolated** | Real smaller runs, with their trend extended to the target | You run 1, 2 and 5 km, then predict your marathon time | P450 and FeMoco selected CI, FeMoco DMRG series |
| **Finished, error not strictly bounded** | The run was completed, but nothing guarantees a maximum error | A scale that is usually close, with no stated tolerance | FeMoco AFQMC |

Extrapolation is one way to make a projection, so the first two overlap. Neither is a finished run at the target accuracy of 1.6 mHa.

**Why the AFQMC error is not bounded.** AFQMC uses random sampling, which gives two kinds of error. The random part can be estimated and shrinks with more samples. The other part, called bias, comes from an approximation that keeps the method stable. More samples do not remove it, and its size is not known for certain.

**Effect on the result.** If the true classical cost is higher than the estimate, the quantum target gets easier. If it is lower, the target gets harder.

**Known dispute.** Koh et al. found energies 31.8 and 22.1 mHa below the published P450 DMRG values for two smaller active spaces (D and E), and their own DMRG agreed. The target is 1.6 mHa, so the older DMRG results may not have reached the true answer.

## Classical power

| Input | Value | Status | Evidence |
| --- | --- | --- | --- |
| Watts per core, low | 3.7 W | Secondary | [SPEC result](https://www.spec.org/power_ssj2008/results/res2021q1/power_ssj2008-20210221-01064.html): 468 W for 128 cores. Same processors and memory as the Argonne cluster used by Koh et al., so it is used for both of their costs |
| Watts per core, high | 7.7 W | Secondary | [SPEC result](https://www.spec.org/power_ssj2008/results/res2019q2/power_ssj2008-20190409-00952.html): 432 W for 56 cores. **Stand-in**: Goings et al. do not name their hardware |
| Watts per core, Zhai et al. | 6.6 to 8.5 W | Secondary | **Stand-in**: [servers](https://www.spec.org/power_ssj2008/results/res2022q4/) with two EPYC 9654, 630 to 817 W, divided by 96 cores. The paper used two EPYC 9474F, for which we found no result |
| Watts per GPU node | 7,900 to 8,500 W | Secondary | [Measured](https://arxiv.org/abs/2412.08602) on a similar 8-GPU H100 node during AI work |
| Watts per node (AFQMC) | 1,100 to 1,860 W | Secondary | High end: TOP500 system power divided by node count. Low end: assumed 60% |

SPEC runs a Java workload, so chemistry codes may draw more.

## Quantum gate counts

| Case | Toffoli gates | Logical qubits | Status | Evidence |
| --- | --- | --- | --- | --- |
| P450, THC | 7.8 billion | 1,434 | Verified | Goings et al.; all 447 rows recomputed |
| P450, BLISS-THC | 1.7 billion | 999 | Verified | Caesura et al., Table II |
| FeMoco, THC | 32 billion | 2,196 | Verified | Lee et al. |
| FeMoco, BLISS-THC | 4.3 billion | 1,512 | Verified | Caesura et al., Table VII |
| FeMoco, DFTHC+SA | 1.0 billion | 1,459 | Verified | Low et al., Table I |
| P450, DFTHC+SA | 0.49 billion | 1,150 | Verified | Low et al., Table V. Our calculation from their formula agrees |
| FeMoco, state preparation | 0.73 to 1.36 billion per run | 682 to 833 | Verified | Berry et al., Table I. Two runs needed, for one candidate state |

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
