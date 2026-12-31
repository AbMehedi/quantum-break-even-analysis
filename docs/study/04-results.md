---
description: What the study found for P450 and FeMoco, how each number was obtained, and what it means in practice.
---

# 4. Interpreting the results

## The quantum machines

Before the results, here is what the quantum computer would look like. All cases use the same surface-code model.

| Problem | Algorithm | Physical qubits | Time |
| --- | --- | --- | --- |
| P450 | THC | 4.62 million | 73.1 h |
| P450 | BLISS-THC | 3.30 million | 14.8 h |
| P450 | DFTHC+SA | 3.26 million | 3.9 h |
| FeMoco | THC | 7.50 million | 300.0 h |
| FeMoco | BLISS-THC | 5.03 million | 37.3 h |
| FeMoco | DFTHC+SA | 4.38 million | 8.7 h |

## Result one: P450 is a close call

**Reported result.** With BLISS-THC, P450 breaks even at **0.35–5.8 mW** per qubit against DMRG and **1.9–11 mW** against selected CI.

| Classical method | Classical energy | BLISS-THC | DFTHC+SA |
| --- | --- | --- | --- |
| DMRG | 17–280 kWh | 0.35–5.8 mW | 1.3–22 mW |
| Selected CI | 91–550 kWh | 1.9–11 mW | 7.1–43 mW |

**What does the number mean?** Take 1.9–11 mW. Below 1.9 mW, the quantum computer uses less energy even if the classical run is as cheap as the estimate allows. Above 11 mW, it uses more even if the classical run is at its most expensive. In between, the answer depends on which classical estimate is right.

**How was it obtained?** Published core-hours times 3.7–7.7 W per core, divided by 3.30 million qubits × 14.8 hours. [Chapter 3](03-break-even-power.md#a-worked-example) shows every step.

**Supporting evidence.** The quantum side was checked against all 447 rows of the cost tables published by Goings et al. Logical qubits matched exactly, and gate counts within 5%. The classical side is weaker: both costs are estimates, not finished runs.

**Practical interpretation.** With BLISS-THC, every value is below the 15–30 mW of the current electronics level. The 1–2 mW future design falls inside or close to the ranges. P450 is therefore undecided even for a very efficient machine.

## Result two: FeMoco gives more room

**Reported result.** FeMoco breaks even at **13–22 mW** against AFQMC and **11–400 mW** against selected CI.

| Classical method | Classical energy | BLISS-THC | DFTHC+SA |
| --- | --- | --- | --- |
| AFQMC | 2,500–4,200 kWh | 13–22 mW | 65–110 mW |
| Selected CI | 2,100–75,000 kWh | 11–400 mW | 56–2,000 mW |
| DMRG projection | 15–31 million kWh | 80–170 W | 400–830 W |

**What does the number mean?** The FeMoco calculation is far more expensive on a classical computer, so the quantum computer has a larger energy budget. The wide 11–400 mW range reflects how uncertain the classical extrapolation is.

**How was it obtained?** The same formula. For AFQMC, node-hours and power per node replace core-hours and watts per core: 1,280 nodes × 1.75 hours × 1.1–1.86 kW.

**Supporting evidence.** With the newest algorithm, our model gives 4.38 million qubits and 8.7 hours. Low et al. report 4.5 million and 8.6 hours. The AFQMC and DMRG costs are second-hand, because we could not read the original papers.

**Practical interpretation.** The 1–2 mW future design clearly wins. At 15–30 mW the result is undecided with BLISS-THC.

!!! tip "The most important lesson in the tables"
    Look at the last row. Against the old DMRG projection, the quantum computer may draw 80–170 **watts** per qubit and still win. Against AFQMC the limit is **thousands of times lower**. The molecule and the quantum computer are the same. Only the classical method changed.

    A claim that quantum computing saves energy means little until it names the classical method it was compared with.

## Effect of better algorithms

**What changed?** DFTHC+SA needs fewer Toffoli gates than BLISS-THC, so the run is shorter.

**Why did the results improve?** The target depends on qubits × hours. The number of qubits hardly moves, but the time drops sharply.

| | THC | BLISS-THC | DFTHC+SA |
| --- | --- | --- | --- |
| P450, million qubit-hours | 338 | 48.7 | 12.8 |
| FeMoco, million qubit-hours | 2,250 | 188 | 38.0 |
| P450 target against selected CI | 0.27–1.6 mW | 1.9–11 mW | 7.1–43 mW |
| FeMoco target against AFQMC | 1.1–1.9 mW | 13–22 mW | 65–110 mW |

The THC targets are extra checks for this guide. The other targets are in the report.

**Quantitative comparison.** Moving from BLISS-THC to DFTHC+SA raises every target by about four to five times.

**Scientific implication.** The FeMoco target against AFQMC moves from 13–22 mW to 65–110 mW, above the current electronics level. A change in the algorithm has the same effect as making the hardware four to five times more efficient.

**Better qubits help too.** If the qubit error rate falls from 0.1% to 0.01%, each logical qubit needs fewer physical qubits and the run is shorter. The P450 target against selected CI rises from 1.9–11 mW to 13–80 mW.

## Energy per answer

The same results, now as energy for one quantum run:

| Power per qubit | P450, BLISS-THC | P450, DFTHC+SA | FeMoco, BLISS-THC | FeMoco, DFTHC+SA |
| --- | --- | --- | --- | --- |
| 1–2 mW | 49–97 kWh | 13–26 kWh | 190–380 kWh | 38–76 kWh |
| 15–30 mW | 730–1,500 kWh | 190–380 kWh | 2,800–5,600 kWh | 570–1,100 kWh |
| 6–12 W | 290,000–580,000 kWh | 77,000–150,000 kWh | 1.1–2.3 million kWh | 230,000–460,000 kWh |
| *Classical, for comparison* | *17–550 kWh* | *17–550 kWh* | *2,100–75,000 kWh* | *2,100–75,000 kWh* |

The classical FeMoco range leaves out the DMRG projection.

Who uses less energy? "Undecided" means that the two ranges overlap.

| Hardware level | P450, BLISS-THC | P450, DFTHC+SA | FeMoco, BLISS-THC | FeMoco, DFTHC+SA |
| --- | --- | --- | --- | --- |
| Future design | Undecided | Undecided | **Quantum** | **Quantum** |
| Current electronics | **Classical** | Undecided | Undecided | **Quantum** |
| Scaled from today | **Classical** | **Classical** | **Classical** | **Classical** |

## Carbon

![Operational carbon for one FeMoco answer on three grids](../images/study/carbon-light.svg#only-light)
![Operational carbon for one FeMoco answer on three grids](../images/study/carbon-dark.svg#only-dark)

**Reported result.** On the same grid, the method that uses less energy also emits less carbon in operation. On different grids this can flip.

Compare two bars in the figure. The quantum computer in South Africa emits 130–260 kg CO~2~e. The classical run in Norway emits 69–120 kg, although it uses **far more energy**. The same calculation differs by about 25 times between these two countries.

**Practical interpretation.** Choosing where to compute can matter as much as choosing how. Emissions from making the machines are not included.

!!! example "Extra check: how solid is the flip?"
    It is narrow against AFQMC. The highest classical value in Norway is 117 kg and the lowest quantum value in South Africa is 131 kg, a gap of about 12%. Against selected CI in Norway (60–2,100 kg) the ranges overlap, so that case is undecided.

## Check yourself

??? question "Why does DFTHC+SA leave P450 undecided at 1–2 mW, when it uses only 13–26 kWh?"
    Because the lowest DMRG estimate is 17 kWh, inside that range. Against selected CI alone (91–550 kWh) the quantum computer would win.

??? question "FeMoco needs a bigger quantum computer than P450. Why is its target easier?"
    Its quantum cost is larger, but its classical cost grows even more. The target depends on the ratio of the two.
