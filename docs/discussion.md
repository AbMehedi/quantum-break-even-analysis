# Discussion

What the [Results](results.md) mean, and how far to trust them. Values assume 0.1% qubit error and one quantum run.

## Who wins, by hardware

The model today uses BLISS-THC. Hardware rows compare quantum energy with the classical ranges.

| Quantum hardware | P450 (classical: 17 to 550 kWh) | FeMoco (AFQMC: 2,500 to 4,200 kWh) |
| --- | --- | --- |
| 1 to 2 mW, future design | 49 to 97 kWh: **undecided**, mostly below selected CI | 190 to 380 kWh: **quantum lower** |
| 15 to 30 mW, today's best electronics* | 730 to 1,460 kWh: **classical lower** | 2,800 to 5,600 kWh: **undecided** |
| 6 to 12 W, scaled from today | 290,000 to 580,000 kWh: **classical lower** | 1.1 to 2.3 million kWh: **classical lower** |

*Calculated with the same model for this page; not yet in the generated results.

## Main findings

**1. Hardware efficiency decides the answer.** Power per qubit causes about 67% of the variation for P450. Next are qubit error rate (16%) and algorithm (8%). Watts per core is under 1%.

**2. FeMoco is the better case for quantum.** Its classical cost is higher, so its power target is easier to reach.

**3. The classical baseline changes the story.** Against the DMRG projection, FeMoco breaks even at 80 to 170 W per qubit. Against the 2026 AFQMC run it is 13 to 22 mW, thousands of times stricter. A claim of quantum advantage must name its classical method.

**4. Better algorithms help as much as better hardware.** With DFTHC+SA, FeMoco's target against AFQMC rises from 13–22 mW to about 65–110 mW. That is above today's best electronics estimate, so quantum would use less energy there too. For P450, the gate count implied by the same paper raises the target from 0.35–11 mW to about 1.3–43 mW. Neither is in the generated results yet.

**5. Location matters for carbon.** The same energy emits up to 37 times more on the dirtiest grid in our range than on the cleanest.

## What this means

- **Hardware designers** get a target: milliwatts per physical qubit, not watts.
- **Chemists** can cut emissions now by choosing an efficient classical method and a clean grid.
- **Claims that quantum is greener** hold only under stated hardware, algorithm and baseline assumptions.

## When classical computers reach their limit

Classical methods cannot solve every problem. This study does not claim that they can. It compares energy only where a classical answer is within reach.

| Case | What break-even power means |
| --- | --- |
| Classical can solve it | The energy comparison is valid |
| Classical can solve it, but at a very high cost | Still valid, and the quantum target gets easier |
| Classical cannot reach the required accuracy | There is no classical energy to compare with, so break-even power does not apply. The question becomes whether quantum can solve it at all |

**Why P450 and FeMoco can be compared.** Published classical cost estimates exist for both. The limit also depends on the method, and it moves: the cost of FeMoco fell from a projected 4.08 billion core-hours with DMRG to an AFQMC run of under two hours on a supercomputer.

**What remains uncertain.** Most of these costs are projected or extrapolated, and the AFQMC error is not strictly bounded ([what these labels mean](data.md#how-finished-is-each-classical-cost)). If a classical method never reaches the target accuracy, its energy figure is only a lower bound, and the true quantum target would be easier. For larger molecules, quantum computers may win because classical methods fail. This study does not test that.

## Limitations

| Limitation | Effect |
| --- | --- |
| No such quantum computer exists | All quantum numbers are projections |
| The 1 to 2 mW design assumes near-ideal cooling and a different error-correction code | Real power is probably higher |
| P450 and FeMoco classical costs are mostly extrapolated | Break-even ranges are wide |
| AFQMC error is not strictly bounded | The FeMoco comparison may not be at equal accuracy |
| Goings et al. do not name their hardware | The top of the watts-per-core range is a stand-in |
| "CPU time" in Goings et al. appears to mean time × threads | Energy could be lower if threads shared cores |
| Preparing the quantum starting state is not counted | Quantum energy is understated |
| Manufacturing is not included | Carbon is understated on both sides |

**Possible bias.** Only two molecules are studied, and both were chosen by earlier papers as good candidates for quantum computers. The results should not be applied to chemistry in general.
