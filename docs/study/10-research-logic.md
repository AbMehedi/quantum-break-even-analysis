---
description: The full argument of the study on one page, from inputs to conclusions, with its contribution and limits.
---

# 10. Research logic and contribution

## The whole study in one diagram

```mermaid
flowchart TD
  subgraph IN[Published inputs]
    A[Core-hours<br/>Goings, Koh]
    B[Watts per core<br/>SPECpower]
    C[Gates and logical qubits<br/>Lee, Caesura, Low]
    D[Hardware power<br/>Fellous-Asiani, Parker]
    E[Grid intensity<br/>Ember]
  end
  A --> F[Classical energy]
  B --> F
  C --> G[Physical qubits and hours<br/>surface-code model]
  F --> H[Break-even power]
  G --> H
  H --> I{Hardware below<br/>the target?}
  D --> I
  I --> J[Energy verdict]
  J --> K[Carbon verdict]
  E --> K
  H --> L[Sensitivity ranking]
```

## From question to conclusion

| Step | Question | Method | Finding |
| --- | --- | --- | --- |
| 1 | How much energy does the classical run use? | Core-hours × watts per core | 17–550 kWh for P450; 2,100–75,000 kWh for FeMoco with newer methods |
| 2 | How big is the quantum run? | Surface-code model | With BLISS-THC, 3.30 million qubits for 14.8 h, and 5.03 million for 37.3 h |
| 3 | How much power is allowed? | Divide step 1 by step 2 | 0.35–11 mW for P450; 11–400 mW for FeMoco |
| 4 | Can hardware meet that? | Compare with three published levels | Perhaps at 1–2 mW. Not at 6–12 W |
| 5 | Does carbon agree? | Multiply by grid intensity | Same winner on one grid. It can flip across grids |
| 6 | What should be studied next? | Sobol indices | Power per qubit first, then error rate |

Each step needs only the one before it and one new input. That makes the argument easy to check and easy to update.

## How the findings answer the question

> How efficient must a quantum computer be to use less energy than a classical computer?

Steps 1 to 3 give the **number**. Step 4 shows it is **not met** by technology scaled from today, and could be met by an optimised design. Steps 5 and 6 show when the answer **changes**: with location, and with what we learn about hardware.

## Main contribution

1. **Break-even targets in energy and carbon** for P450 and FeMoco, with several classical methods and quantum algorithms costed in the same way.
2. **Carbon beside energy**, showing when the grid changes the winner.
3. **A ranking of the assumptions** behind the P450 result, so others know which numbers need better data.

The parts are not new. Core-hours, gate counts and power estimates were all published. What is new, as far as we found, is joining them for these two molecules.

## Scientific significance

- It turns a vague hope ("quantum will be greener") into a **testable condition**.
- It shows that **algorithm research is energy research**.
- It shows that the **classical baseline** can matter more than the quantum computer.

## What we cannot conclude yet

- That quantum computers will save energy in chemistry.
- Which side wins on P450, even with very efficient hardware.
- Total climate impact, because manufacturing is missing.
- Anything about molecules other than these two.

## Final takeaway

!!! success "In two sentences"
    To use less energy than the newer classical methods on these two problems, a quantum computer with millions of qubits would have to run on **milliwatts per physical qubit, not watts**, with cooling and control included. Whether that happens depends mostly on hardware nobody has built, on algorithms that are still improving, and on which classical method and power grid it is compared with.

## Check yourself

??? question "Explain the study to a friend in three sentences."
    One possible answer: We looked up how much computing two hard chemistry problems need on ordinary computers and turned that into energy. We then worked out how little power each qubit of a future quantum computer could draw while using less energy than that. The limit is a few milliwatts to a few hundred milliwatts per qubit, and machines scaled from today's technology would need watts.
