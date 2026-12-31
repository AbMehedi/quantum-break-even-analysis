# Background

## Why this matters

Some molecules contain metal atoms whose electrons interact so strongly that ordinary chemistry software gives unreliable answers. Accurate classical methods exist but are expensive. Quantum computers are often proposed as the solution, usually because they would be *faster*. Whether they would also use *less energy* is a separate question, and it is rarely answered for chemistry.

## Terms you need

| Term | Meaning |
| --- | --- |
| Active space | The electrons and orbitals treated accurately. "63e, 58o" means 63 electrons in 58 orbitals |
| Chemical accuracy | An error of at most 1.6 mHa (1 kcal/mol) |
| DMRG, selected CI, AFQMC | Classical methods for hard molecules |
| QPE | Quantum phase estimation, the quantum algorithm that finds the energy |
| THC, BLISS-THC, DFTHC+SA | Ways to encode the molecule for QPE. Later ones need fewer gates |
| Toffoli gate | The expensive quantum operation. Its count sets the runtime |
| Physical and logical qubits | Many error-prone physical qubits combine into one reliable logical qubit |
| Surface code | The error-correction scheme used here |
| Break-even power | Power at which quantum and classical energy are equal |

## What others have done

| Study | What it gives us | What it leaves out |
| --- | --- | --- |
| [Goings et al. 2022](https://doi.org/10.1073/pnas.2203533119) | Classical and quantum cost for P450, with open data | Energy; the classical hardware is not named |
| [Lee et al. 2021](https://doi.org/10.1103/PRXQuantum.2.030305) | THC gate counts for FeMoco | Energy |
| [Caesura et al. 2025](https://arxiv.org/abs/2501.06165) | BLISS-THC: 4.6 times fewer gates for P450 | Energy |
| [Low et al. 2025](https://arxiv.org/abs/2502.15882) | DFTHC+SA: 4.3 times fewer gates again for FeMoco | Energy |
| [Koh et al. 2026](https://arxiv.org/abs/2611.34889) | Selected-CI cost for P450 and FeMoco, with price and time break-even | Energy, power and carbon |
| [Fellous-Asiani et al. 2023](https://doi.org/10.1103/PRXQuantum.4.040319) | Power per qubit for an optimised future machine | Chemistry problems |
| [Parker and Vermeer 2023](https://arxiv.org/abs/2304.14344) | Power per qubit scaled from today's machines | Chemistry problems |
| [Cordier et al. 2025](https://doi.org/10.1088/2058-9565/adc0ba) | Life-cycle carbon of a quantum computer | A matched chemistry problem |

## The gap

One group of studies counts qubits and gates for chemistry. Another estimates the power of quantum machines. Among the papers we checked, none joins the two for P450 and FeMoco to give an energy and carbon break-even. A final literature search is still needed before publication.

## Research questions

| | Question | Proposed hypothesis |
| --- | --- | --- |
| **RQ1** | How little power per physical qubit must a quantum computer use to beat classical methods on energy? | For P450 the target is below 15 mW, the low end of what control electronics alone need today |
| **RQ2** | How much does the choice of classical method change the answer? | For FeMoco it moves the target by more than 100 times |
| **RQ3** | How do grid location and manufacturing change the carbon result? | On different grids, location can reverse which side emits less |
| **RQ4** | Which assumptions control the result? | Power per qubit matters more than all other inputs together |

RQ1, RQ2 and RQ4 have first results. RQ3 is only partly answered: manufacturing and different-grid cases are not coded yet.
