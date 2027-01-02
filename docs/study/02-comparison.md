---
description: The classical methods and quantum algorithms in the study, how each works, and whether the comparison is fair.
---

# 2. What is compared

The study compares two ways to get the same number: the ground-state energy of one fixed molecular model, with a target error of 1.6 mHa.

## The classical side

=== "DMRG"

    **Density matrix renormalization group.** Arranges the orbitals in a line and keeps only the strongest links between the two halves of that line. The number of links kept is the *bond dimension*. More links give a better answer and cost more.

    **Used for:** P450 (4,570 to 36,564 core-hours, [Goings et al. 2022](https://doi.org/10.1073/pnas.2203533119)) and FeMoco (a projection of 4.08 billion core-hours).

=== "Selected CI"

    **Selected configuration interaction.** Most electron arrangements barely matter. This method searches for the important ones, solves the problem with those, and estimates the effect of the rest.

    **Used for:** P450 (about 24,500 to 71,100 core-hours) and FeMoco (0.58 to 9.7 million core-hours), both from [Koh et al. 2026](https://arxiv.org/abs/2611.34889).

=== "AFQMC"

    **Auxiliary-field quantum Monte Carlo.** Uses random sampling to approach the ground state. Despite the name, it runs on ordinary computers. Here it is combined with a neural network. It needs a guiding guess, and that guess leaves an error that is not strictly bounded.

    **Used for:** FeMoco, 1,280 supercomputer nodes for 1.75 hours.

## The quantum side

All three quantum options use the same main algorithm, **quantum phase estimation** (QPE). They differ in how they load the molecule into the quantum computer. That loading step is repeated a huge number of times, so making it cheaper saves a lot.

| Algorithm | Main idea | Toffoli gates, P450 | Toffoli gates, FeMoco |
| --- | --- | --- | --- |
| **THC** ([Lee et al. 2021](https://doi.org/10.1103/PRXQuantum.2.030305)) | Compress the electron repulsion data into small factors | 7.8 billion | 32 billion |
| **BLISS-THC** ([Caesura et al. 2025](https://doi.org/10.1103/yngp-5fpm)) | Use the fixed number of electrons to shrink the problem first | 1.7 billion | 4.3 billion |
| **DFTHC+SA** ([Low et al. 2025](https://doi.org/10.1103/pb2g-j9cw)) | Better compression, plus "spectral amplification" that needs fewer repetitions | 0.49 billion* | 1.0 billion |

*Published in Table V of that paper; our calculation agrees. See [Evidence](08-evidence.md#the-derived-gate-count).

BLISS-THC is the main case in the report. DFTHC+SA shows what a newer algorithm changes.

## The three hardware levels

Because the power of a future machine is unknown, the break-even power is compared with three published levels.

| Level | Power per physical qubit | Where it comes from |
| --- | --- | --- |
| **Future design** | 1–2 mW | An optimised model of a full machine, with electronics better than today's ([Fellous-Asiani et al. 2023](https://doi.org/10.1103/PRXQuantum.4.040319)) |
| **Current electronics** | 15–30 mW | The same design with the best control electronics available when it was written |
| **Scaled from today** | 6–12 W | Extrapolated from existing machines ([Parker and Vermeer 2023](https://arxiv.org/abs/2304.14344); [Dallaire-Demers et al. 2026](https://arxiv.org/abs/2603.25519)) |

The top level draws up to 12,000 times more than the bottom one. Keep that in mind: it is the largest uncertainty in the study.

## What is measured

| Metric | Unit | Question it answers |
| --- | --- | --- |
| Break-even power per qubit | mW | How efficient must the hardware be? |
| Energy per answer | kWh | Which side uses less, for a given hardware level? |
| Operational carbon | kg CO~2~e | Does the location change the winner? |
| Total Sobol index | 0 to 1 | Which assumption matters most? |

Price and speed are not compared. Koh et al. cover those.

## Is it a fair comparison?

| Question | Answer |
| --- | --- |
| Same molecule and same model size? | **Yes** |
| Same accuracy target? | **Mostly.** Quantum gate counts assume 1 mHa for the energy readout, inside the 1.6 mHa target. The AFQMC error is not strictly bounded |
| Same boundary for energy? | **Yes.** Whole server on one side, qubits with their cooling and control on the other. Building overhead is left out of both |
| Same level of proof? | **No.** The AFQMC case is a completed run. The other four classical costs are estimates or extrapolations, and every quantum cost is a projection |

A chemist usually needs the *difference* between two energies, not one energy. That takes two calculations on either side, so it should not change the comparison much.

## Check yourself

??? question "Why not choose the single best classical method and compare with that?"
    Because nobody agrees which one is best. The methods give different costs, and for P450 even different energies. Showing them side by side reveals how much the answer depends on that choice.

??? question "Why does a better way of loading the molecule save so much?"
    Phase estimation repeats the loading step very many times. A saving in each repetition, or in the number of repetitions, multiplies through the whole run.
