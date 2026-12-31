---
description: What the study means for the environment, cost, science and practice.
---

# 7. Broader implications

## Environment

**Efficiency and cleanliness are separate choices.** On one grid, less energy means less operational carbon. Across grids it may not.

| Method, one FeMoco answer | Energy | Norway | World average | South Africa |
| --- | --- | --- | --- | --- |
| Classical, AFQMC | 2,500–4,200 kWh | 69–120 kg | 1,100–1,900 kg | 1,700–2,900 kg |
| Classical, selected CI | 2,100–75,000 kWh | 60–2,100 kg | 980–34,000 kg | 1,500–52,000 kg |
| Quantum, future design | 190–380 kWh | 5.3–11 kg | 86–170 kg | 130–260 kg |
| Quantum, current electronics | 2,800–5,600 kWh | 79–160 kg | 1,300–2,600 kg | 2,000–3,900 kg |

Carbon is in kg CO~2~e. The quantum rows use BLISS-THC.

**Manufacturing may dominate.** The study counts only electricity used while running. For the main design in [Cordier et al. 2025](https://doi.org/10.1088/2058-9565/adc0ba), more than 75% of the climate impact did *not* come from electricity use. That study assumed the low-carbon grid of Quebec, so the share would be smaller elsewhere. Our carbon numbers are therefore too low on both sides.

## Cost

This study does not compare prices. [Koh et al. 2026](https://arxiv.org/abs/2611.34889) do, and their result points the same way. Even at an optimistic US$7,000 per hour for a whole quantum computer, classical computing stays cheaper for six of their seven systems. Only FeMoco depends on the classical method and on how its cost is extrapolated.

Two different questions, energy and price, single out the same molecule as the better case for quantum computing.

## Science

- **Baselines decide conclusions.** One change of classical method moved the FeMoco target by thousands of times.
- **Classical methods keep improving.** Quantum advantage is a race against a moving opponent.
- **Neighbouring fields need to report compatible numbers.** Chemistry papers rarely give power, and hardware papers rarely give a matched problem. That is why this study was needed.

## Practice

=== "Hardware builders"

    Aim for **milliwatts per physical qubit, not watts**, with cooling and control included. Report the power of the complete machine, because a figure for the qubits alone cannot be used in a comparison like this one.

=== "Algorithm designers"

    Your work counts as much as better hardware. DFTHC+SA relaxes the power target four to five times compared with BLISS-THC. Reporting qubits × hours, beside the gate count, would make the energy effect visible.

=== "Chemists"

    You can act now. An efficient classical method and a clean grid lower emissions today, without waiting for a quantum computer.

=== "Funders and policy makers"

    Ask three questions of any "green quantum" claim. Compared with **which classical method**? At **what power per qubit**? On **which grid**?

## Compared with other technologies

| System | Power | Source |
| --- | --- | --- |
| Server core | 3.7–7.7 W | SPECpower results |
| Supercomputer node used for the FeMoco AFQMC run | Up to 1.86 kW | TOP500 total divided by nodes |
| That full supercomputer | 42.2 MW | TOP500 |
| Quantum computer scaled from today, to break one public key | About 125 MW | [Parker and Vermeer 2023](https://arxiv.org/abs/2304.14344) |
| Quantum computer for FeMoco at 1–2 mW per qubit | 5–10 kW | Extra check, [chapter 5](05-feasibility.md#the-energy-budget-of-the-whole-machine) |

A single **qubit** scaled from today's technology (6–12 W) would draw about as much as a **server core**, or more. The quantum computer needs millions of them. This is why the target has to be so low.

## What the study does not imply

- It does **not** say that quantum computers will save energy in chemistry.
- It does **not** say that they cannot. It gives the condition under which they would.
- It does **not** say that solving the FeMoco model would lead directly to better fertiliser, or that the P450 model would give a new drug. One energy value is a small step in a long research process.

## Check yourself

??? question "A company says its future quantum computer is 'greener than a supercomputer'. What is missing?"
    The problem being solved, the classical method, the power of the complete machine, the grid for each side, and whether manufacturing is included.
