---
description: Why P450 and FeMoco are hard to simulate, why energy matters, and the terms used in the study.
---

# 1. The research problem

## What problem does the study address?

Some molecules are so hard to simulate that they have become standard test cases for future quantum computers. Many papers estimate how *fast* a quantum computer would solve them. Very few ask how much *energy* it would use.

A faster machine is not always a more efficient one. A quantum computer with millions of qubits also needs cooling and control electronics, and these draw power for as long as the calculation runs.

> How efficient must a quantum computer be to use less energy, and emit less carbon, than a classical computer solving the same problem?

## The two molecules

| | Cytochrome P450 | FeMoco |
| --- | --- | --- |
| What it is | A family of enzymes in the human body | The active part of the nitrogenase enzyme |
| What it does | Breaks down many drugs | Turns nitrogen from the air into ammonia |
| Why it is hard | An iron atom with strongly interacting electrons | Several metal atoms with strongly interacting electrons |
| Model used here | 63 electrons in 58 orbitals | 113 electrons in 76 orbitals |

## Why are they difficult?

Electrons repel each other, so each one's behaviour depends on all the others. In most molecules a simple average works well. Around metal atoms it often fails, because many different electron arrangements matter at the same time. Chemists call this **strong correlation**.

The number of possible arrangements then explodes.

!!! example "Extra check: counting the arrangements"
    Take the P450 model: 63 electrons in 58 orbitals, with 34 spin-up and 29 spin-down. This is the spin state used by Koh et al.

    $$
    \binom{58}{34}\times\binom{58}{29} \approx 4\times10^{32}
    $$

    No computer can store a list that long. Every practical method, classical or quantum, is a way to avoid writing it down.

There is a second difficulty. The answer must be very precise. Chemists usually want an error below 1.6 mHa (about 1 kcal/mol), called **chemical accuracy**, because larger errors can change the predicted chemistry.

## Why is it important?

- **For chemistry:** simple methods can give wrong answers for these molecules, and accurate ones need a lot of computing time.
- **For energy use:** if quantum computers are to be called a greener option, someone has to check the energy.
- **For hardware design:** engineers need a target. "Use less power" is not a target. "Stay below 11 mW per qubit" is.

## Why has nobody just calculated it?

Two kinds of paper exist, and they rarely meet.

```mermaid
flowchart LR
  A[Chemistry papers<br/>count qubits, gates, hours] --> G{The gap}
  B[Hardware papers<br/>estimate watts per qubit] --> G
  G --> C[This study<br/>energy and carbon break-even]
```

In the papers we checked, nobody joins the two for P450 and FeMoco. The closest study, [Koh et al. 2026](https://arxiv.org/abs/2611.34889), compares time and price, not energy or carbon.

## Key terms

### Chemistry

| Term | Meaning |
| --- | --- |
| Ground-state energy | The lowest energy the electrons can have. This is the "answer" both computers must find |
| Active space | The electrons and orbitals treated accurately. "63e, 58o" means 63 electrons in 58 orbitals |
| Hartree (Ha), mHa | Unit of energy for electrons. 1 mHa is one thousandth of a hartree |
| Chemical accuracy | An error of at most 1.6 mHa |

### Classical computing

| Term | Meaning |
| --- | --- |
| Core-hour | One processor core working for one hour |
| Watts per core | Power of the whole server divided by its number of cores |
| DMRG, selected CI, AFQMC | Three methods for hard molecules, explained in [chapter 2](02-comparison.md) |

### Quantum computing

| Term | Meaning |
| --- | --- |
| Physical qubit | One real device on the chip. It makes errors often |
| Logical qubit | Many physical qubits acting together as one reliable qubit |
| Surface code | The error-correction scheme assumed here |
| Code distance \(d\) | How strongly a logical qubit is protected. Larger is safer but needs more physical qubits |
| Toffoli gate | A costly quantum operation. The number of them sets the running time |
| Magic-state factory | A part of the machine that prepares the special states Toffoli gates need |
| QPE | Quantum phase estimation, the algorithm that reads out the energy |

### Energy and carbon

| Term | Meaning |
| --- | --- |
| Break-even power | The power per physical qubit at which both computers use equal energy |
| Grid intensity | Carbon emitted per kWh of electricity, in g CO~2~e/kWh |
| PUE | Extra energy a data centre spends on cooling the building and on power losses |

## Check yourself

??? question "Why can a quantum computer be faster and still use more energy?"
    Energy is power multiplied by time. If it finishes in a tenth of the time but draws a hundred times the power, it uses ten times the energy.

??? question "Why is the accuracy target part of the question?"
    Because a rough answer is cheap. A comparison is fair only if both computers reach the same accuracy.
