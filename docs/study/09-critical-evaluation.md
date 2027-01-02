---
description: The weak points of the study, including some that the report does not discuss, and what each would do to the result.
---

# 9. Critical evaluation: what should we question?

Good research shows where it could be wrong. Points marked **new** come from extra checks for this guide and are not discussed in the report.

## The short list

| Issue | Pushes the target | How much |
| --- | --- | --- |
| Several quantum runs are needed | Down | 2 runs halve it |
| Watts per core for selected CI is too high (**new**) | Down | Upper values halved |
| Preparing the starting state is not counted | Down | Unknown |
| Classical methods improve | Down | Unknown |
| Real errors fall more slowly than the model assumes (**new**) | Down | Possibly several times |
| More magic-state factories (**new**) | Up | About 2.5–2.8 times with 16 |
| Newer quantum algorithms | Up | 4–5 times with DFTHC+SA |
| Lower qubit error rate | Up | About 7 times at 0.01% |

"Down" makes life harder for the quantum computer.

## Methodological assumptions

**Are the baselines appropriate?** They are the best published ones we found, but there is no agreed winner. Four of the five are estimates or extrapolations.

**Is power per qubit a sensible unit?** It assumes that machine power grows in step with the number of qubits. Real machines have fixed overheads, so a small machine looks worse per qubit and a large one better.

**Is one run enough?** Only with a good starting state. The energy needed to prepare that state is also left out.

!!! example "New: the number of factories is a choice, and four is not the best one for energy"
    The model fixes four magic-state factories, following earlier papers. More factories need more qubits but shorten the run. If every qubit draws the same power, the trade is worth it:

    | Factories | P450 qubits | P450 hours | Target against selected CI | FeMoco target against AFQMC |
    | --- | --- | --- | --- | --- |
    | **4 (report)** | 3.30 million | 14.8 | 1.9–11 mW | 13–22 mW |
    | 8 | 3.84 million | 8.0 | 3.0–18 mW | 22–37 mW |
    | 16 | 4.98 million | 4.0 | 4.6–28 mW | 37–63 mW |

    A machine designed for low energy could therefore face an easier target than the report states. The limit is how fast gates can be processed. With 16 factories one Toffoli gate is needed every 8 to 9 microseconds, faster than the 10 microseconds usually assumed for decoding and reacting, so the 16-factory row is probably out of reach.

## Data and evidence

**Are the sources reliable?** The gate counts are, and one set was recomputed in full. The FeMoco AFQMC and DMRG costs are second-hand. Several sources are preprints.

**Is the comparison reproducible?** Yes for the calculation. The code and inputs are open. The underlying classical runs cannot be repeated without a supercomputer.

!!! example "New: the 11 mW and 400 mW values mix two computers"
    Koh et al. ran their largest jobs on servers for which we have a benchmark of **3.7 W** per core. The report applies the whole range of 3.7–7.7 W, and 7.7 W is a stand-in for the older servers of *another* paper.

    With 3.7 W throughout, the selected-CI targets become:

    | | Report | At 3.7 W per core |
    | --- | --- | --- |
    | P450 | 1.9–11 mW | 1.9–5.4 mW |
    | FeMoco | 11–400 mW | 11–190 mW |

    Chemistry codes may draw more than the benchmark, so the true value could lie in between. The report's upper values are generous to the quantum computer.

**"CPU time" is not fully defined.** In Goings et al. it appears to mean wall time multiplied by threads. If two threads shared one core, the real energy could be lower.

## Technical limitations

- **Nothing here has been demonstrated.** No experiment has run a chemistry problem of this size on error-corrected qubits.
- **The 1–2 mW design was made for another error-correcting code**, and it assumes near-ideal cooling.
- **Errors may fall more slowly.** The model assumes ten times fewer errors per step in code distance. One published experiment measured 2.14. See [chapter 5](05-feasibility.md#can-existing-technology-do-this).
- **AFQMC accuracy is not strictly bounded**, so that comparison may not be at equal accuracy.
- **Manufacturing carbon is missing** on both sides.

## Alternative interpretations

**"Hardware power matters most" could mean "we know least about it".** The index of 0.67 reflects a range of 12,000 times. With a range of 1–30 mW, the error rate ranks first. [Chapter 6](06-sensitivity.md#how-sensitive-is-the-ranking-to-assumptions) shows this.

**"FeMoco favours quantum" could mean "FeMoco classical methods are less mature".** The best known classical cost fell from 4.08 billion core-hours to a run of under two hours on a supercomputer. If that continues, the advantage shrinks.

**"Location can flip the winner" is true, but narrow in our example.** The two ranges are only about 12% apart, and one end rests on an assumed value for node power.

**Energy may be the wrong thing to optimise.** A user might care more about time, price or total life-cycle carbon.

## Generalizability

P450 and FeMoco were chosen by earlier studies **because they looked promising for quantum computers**. That is selection bias. Results for these two should not be applied to chemistry in general.

- **Easier molecules:** classical methods are cheap, so the target would be stricter.
- **Harder molecules:** quantum might do better, but nobody has matched costs for them.
- **Other tasks**, such as breaking encryption: the equation still works, but the numbers do not carry over.

S. Lee et al. (2023) reviewed the evidence and concluded that an exponential quantum advantage across chemistry has yet to be shown.

## What survives the criticism?

| Conclusion | Verdict |
| --- | --- |
| The target is in milliwatts, not watts, against modern classical methods | **Robust.** It holds for nearly every combination in this guide |
| A machine at 6–12 W per qubit would lose | **Holds for every case in the report** at a 0.1% error rate, except against the old FeMoco DMRG projection. A newer algorithm, better qubits and more factories together could change this for FeMoco |
| The classical method can move the target by thousands of times | **Robust** |
| FeMoco is a better case than P450 | **Likely**, but it depends on second-hand and extrapolated costs |
| The exact ranges, such as 0.35–11 mW | **Indicative only** |
| Power per qubit is the most important input | **True for the chosen ranges** |

## Check yourself

??? question "Which single new measurement would help most?"
    A second, independent estimate of the power a complete surface-code machine needs per qubit. It would narrow the widest range in the study.

??? question "The report could be biased for or against quantum computing. Which is it?"
    Both effects are present. One run, no preparation energy and 7.7 W per core favour quantum. Four factories and a 0.1% error rate make its target stricter than it could be.
