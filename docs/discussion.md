# Discussion

What the [Results](results.md) mean, and how far to trust them. Values assume 0.1% qubit error and one quantum run, except where point 7 says otherwise.

## Who wins, by hardware

The model today uses BLISS-THC. Hardware rows compare quantum energy with the classical ranges.

| Quantum hardware | P450 (classical: 91 to 260 kWh) | FeMoco (classical: 2,100 to 36,000 kWh) |
| --- | --- | --- |
| 1 to 2 mW, future design | 49 to 97 kWh: **undecided**, mostly below the classical range | 190 to 380 kWh: **quantum lower** |
| 15 to 30 mW, today's best electronics* | 730 to 1,460 kWh: **classical lower** | 2,800 to 5,600 kWh: **undecided** |
| 6 to 12 W, scaled from today | 290,000 to 580,000 kWh: **classical lower** | 1.1 to 2.3 million kWh: **classical lower** |

*Calculated with the same model for this page; not yet in the generated results.

## Main findings

**1. Hardware power decides the answer.** Across the published hardware estimates, the chance that quantum uses less energy falls from nearly 100% to 0% for FeMoco (point 8). What moves the power *target* differs by molecule. For FeMoco it is the choice of classical method (38% of the variation), then qubit error rate (29%) and algorithm (18%). For P450 it is qubit error rate (49%), algorithm (30%) and decoding time (15%). Watts per core is under 1% for both.

**2. FeMoco is the better case for quantum.** Its classical cost is higher, so its power target is easier to reach.

**3. The classical baseline changes the story.** With methods near the accuracy target, the FeMoco target runs from 11 to 190 mW. Against DMRG without extrapolation, which was only projected, it would be about 140 to 180 W. A claim of quantum advantage must name its classical method.

**4. Better algorithms help as much as better hardware.** With DFTHC+SA, FeMoco's target against AFQMC rises from 13–22 mW to about 65–110 mW. That is above today's best electronics estimate, so quantum would use less energy there too. For P450, the gate count in the same paper raises the target from 1.9–5.4 mW to about 7.1–21 mW.

**5. Location matters for carbon.** The same energy emits up to 37 times more on the dirtiest grid in our range than on the cleanest.

**6. Classical energy at equal accuracy is still not settled.** For FeMoco it lies between 2,100 and 36,000 kWh, a factor of 17. The best-supported value is 18,000 to 24,000 kWh, from completed DMRG runs. The true minimum may be lower: a coupled-cluster series used about 450 to 580 kWh and reached a similar energy after an estimated 4 mHa correction, but that leaves out parts of the method. If its full cost stayed near that value, the target would fall to about 2 to 3 mW.

**7. One perfect run is too optimistic.** For FeMoco, preparing the starting state and reaching 95% confidence costs 3.9 to 4.2 bare runs with BLISS-THC, and 5.5 to 6.9 with DFTHC+SA. The targets fall by the same factor:

| FeMoco target | One bare run | 95% confidence |
| --- | --- | --- |
| BLISS-THC, cheapest classical | 11 mW | 2.7 to 2.9 mW |
| BLISS-THC, best-supported classical | 97 to 130 mW | 23 to 32 mW |
| DFTHC+SA, cheapest classical | 56 mW | 8.2 to 10 mW |
| DFTHC+SA, best-supported classical | 480 to 620 mW | 70 to 110 mW |

The 1 to 2 mW design still wins in every row. Today's best electronics, 15 to 30 mW, would lose to the cheapest classical method and win against the best-supported one only with DFTHC+SA. For P450, two runs halve the target to 0.93–2.7 mW with BLISS-THC or 3.5–10 mW with DFTHC+SA, still without any preparation cost.

**8. The chance of advantage depends on which hardware is built.** This counts how many of 100,000 combinations of published ranges favour quantum, with two runs and, for FeMoco, state preparation:

| Hardware, per qubit | FeMoco | P450 (flatters quantum) |
| --- | --- | --- |
| 1 to 2 mW, future design | **Quantum**: over 99% in every case | 27% to 80% with BLISS-THC at 0.1% error; at least 98% otherwise |
| 15 to 30 mW, current electronics | **Undecided**: 0% to 100%, depending on the classical method, algorithm and error rate | 0% to 14% in three of four cases; 41% to 78% with DFTHC+SA at 0.01% error |
| 220 to 360 mW, cooling only | At 0.1% error, 2% or less. At 0.01% error, up to 93% against DMRG | **Classical**: 0% |
| 6 to 12 W, scaled from today | **Classical**: 0% | **Classical**: 0% |

These are shares of sampled combinations, not real-world probabilities. The cooling figure is a minimum, because it leaves out control electronics and decoding. So a machine built that way could do worse than its row suggests.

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

**Why P450 and FeMoco can be compared.** Published classical cost estimates exist for both. The limit also depends on the method, and it moves: the cost of FeMoco fell from a projected 4.08 billion core-hours with DMRG to completed DMRG runs of 2.8 million, and then to an AFQMC run of under two hours on a supercomputer.

**What remains uncertain.** Most of these costs are projected or extrapolated, and the AFQMC error is not strictly bounded ([what these labels mean](data.md#how-finished-is-each-classical-cost)). If a classical method never reaches the target accuracy, its energy figure is only a lower bound, and the true quantum target would be easier. For larger molecules, quantum computers may win because classical methods fail. This study does not test that.

## Limitations

| Limitation | Effect |
| --- | --- |
| No such quantum computer exists | All quantum numbers are projections |
| The 1 to 2 mW design assumes near-ideal cooling and a different error-correction code | Real power is probably higher |
| P450 and FeMoco classical costs are mostly extrapolated | Break-even ranges are wide |
| AFQMC error is not strictly bounded | The FeMoco comparison may not be at equal accuracy |
| Goings et al. do not name their hardware, and no benchmark was found for the processor in Zhai et al. | Their watts per core are stand-ins |
| The costs cover one electronic state. Finding the right state first is not counted | Classical energy is understated for FeMoco |
| The chance of advantage treats every value in a published range as possible, and inputs as independent | It is not a real-world probability |
| Decoding time is sampled up to 63 microseconds, measured at code distance 5. Our machines need distance 13 to 29 | Quantum run times could be longer |
| Slow decoding lengthens the run, but the extra errors while waiting are not modelled | Quantum energy may be understated |
| "CPU time" in Goings et al. appears to mean time × threads | Energy could be lower if threads shared cores |
| State preparation is counted for FeMoco only, in its own table. No cost was found for P450 | P450 quantum energy is understated |
| Failed runs are not repeated in the model. Each run may fail with up to 10% probability | Quantum energy could be up to about 11% higher |
| Searching for the right starting state is not counted on either side | Both energies are understated |
| Manufacturing is not included | Carbon is understated on both sides |

**Possible bias.** Only two molecules are studied, and both were chosen by earlier papers as good candidates for quantum computers. The results should not be applied to chemistry in general.
