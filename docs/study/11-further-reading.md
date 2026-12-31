---
description: Foundational papers, follow-up work, the maths behind the study, open questions and research directions.
---

# 11. Further reading and open questions

## Foundational papers

| Paper | Why read it |
| --- | --- |
| [Reiher et al. 2017](https://doi.org/10.1073/pnas.1619152114), *Elucidating reaction mechanisms on quantum computers* | Made FeMoco a standard test case |
| [Li et al. 2019](https://doi.org/10.1063/1.5063376), *The electronic complexity of the ground-state of the FeMo cofactor of nitrogenase* | Introduced the larger FeMoco model used here |
| [Fowler et al. 2012](https://doi.org/10.1103/PhysRevA.86.032324), *Surface codes: towards practical large-scale quantum computation* | The standard introduction to the surface code |
| [Lee et al. 2021](https://doi.org/10.1103/PRXQuantum.2.030305), tensor hypercontraction | The algorithm and cost model behind our quantum numbers |
| [Gidney and Fowler 2019](https://doi.org/10.22331/q-2019-04-30-135), magic-state factories | The factories that set the running time |

## Follow-up research

| Topic | Paper |
| --- | --- |
| Cheaper algorithms | [Caesura et al. 2025](https://doi.org/10.1103/yngp-5fpm); [Low et al. 2025](https://doi.org/10.1103/pb2g-j9cw) |
| Price and time instead of energy | [Koh et al. 2026](https://arxiv.org/abs/2611.34889) |
| Power of quantum computers | [Fellous-Asiani et al. 2023](https://doi.org/10.1103/PRXQuantum.4.040319); [Parker and Vermeer 2023](https://arxiv.org/abs/2304.14344) |
| Why the field should measure energy | [Auffèves 2022](https://doi.org/10.1103/PRXQuantum.3.020101), *Quantum technologies need a quantum energy initiative* |
| Life-cycle carbon | [Cordier et al. 2025](https://doi.org/10.1088/2058-9565/adc0ba) |
| Error correction in practice | [Google Quantum AI 2025](https://doi.org/10.1038/s41586-024-08449-y), *Quantum error correction below the surface code threshold* |
| Doubts about quantum advantage | [S. Lee et al. 2023](https://doi.org/10.1038/s41467-023-37587-6) |

## The maths worth knowing

| Concept | Used for | Start with |
| --- | --- | --- |
| Units of power and energy | Everything | [Chapter 3](03-break-even-power.md) |
| Logarithms and log scales | Reading the figures | [Chapter 6](06-sensitivity.md) |
| Variance-based sensitivity | Sobol indices | [Saltelli et al. 2010](https://doi.org/10.1016/j.cpc.2009.09.018) and the [SALib guide](https://salib.readthedocs.io) |
| Combinations | Why the molecules are hard | [Chapter 1](01-problem.md) |
| Quantum phase estimation | How the quantum computer reads an energy | The introduction of Lee et al. 2021 |

## Unresolved questions

1. **How much power does a complete surface-code machine need?** Published values span 1 mW to 12 W per qubit.
2. **What is the true classical cost of P450 and FeMoco?** Most values are extrapolated, and the P450 methods disagree on the energy.
3. **How many quantum runs are needed?** This depends on the quality of the starting state.
4. **Does manufacturing change the winner?** It could dominate on clean grids.
5. **What layout uses the least energy?** Studies usually optimise qubits × time or time alone, with a fixed number of factories.

## Research directions

=== "Small projects"

    - Read the original AFQMC and DMRG papers and replace the second-hand FeMoco values.
    - Use a separate watts-per-core value for each classical paper.
    - Add the carbon break-even formula for two different grids.

=== "Medium projects"

    - Extend the sensitivity study to FeMoco, cycle time and number of factories.
    - Find the layout that uses the least energy, with a limit on state delivery.
    - Add manufacturing carbon as a separate line, starting from Cordier et al.

=== "Large projects"

    - Build a second, independent power model for a surface-code machine.
    - Repeat the analysis for other qubit types.
    - Study molecules that were *not* chosen for their quantum promise.

Planned work is tracked in the [Roadmap](../roadmap.md).

## Reproduce it yourself

```bash
make build          # once
make test           # check the model
make results        # recompute the main results
make study-figures  # redraw the figures in this guide
```

Then change a value in `configs/inputs.yaml` and see what moves. Inside `make shell`, the worked example takes a few lines:

```python
from qbreakeven import model

m = model.surface_code(1.7e9, 999, 1e-3)     # P450 with BLISS-THC
print(m.physical_qubits, round(m.hours, 1))  # 3302240 14.8
print(model.breakeven_mw_per_qubit(548, m))  # about 11 mW
```
