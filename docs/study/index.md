---
description: A chapter-by-chapter explanation of the quantum break-even study, from the basic idea to the open questions.
---

# How efficient must a quantum computer be?

Quantum computers are usually sold on speed. This study asks a different question: **for a hard chemistry problem, would a quantum computer use less energy and emit less carbon than an ordinary one?**

Nobody can answer that directly, because no quantum computer of the needed size exists and published guesses of its power differ by thousands of times. So the study turns the question around. It works out how little power the quantum computer *would have to* use in order to win. That limit is called the **break-even power**.

This guide explains the whole study from the ground up. It follows our report, *How Efficient Must a Quantum Computer Be? Energy and Carbon Break-Even for Two Hard Chemistry Problems*.

!!! note "Older numbers"
    This guide and its figures use the inputs of 1 January 2027. Since then the classical costs were re-checked and sorted by accuracy. The current values are in [Results](../results.md): for example, 1.9 to 5.4 mW for P450 instead of 0.35 to 11 mW.

## The answer in one picture

![Break-even power per physical qubit for five classical methods and two quantum algorithms, against three hardware levels](../images/study/breakeven-light.svg#only-light)
![Break-even power per physical qubit for five classical methods and two quantum algorithms, against three hardware levels](../images/study/breakeven-dark.svg#only-dark)

Each bar is a power limit. The grey bands are published estimates of what hardware might draw. **If the hardware sits to the left of a bar, the quantum computer uses less energy.**

- **P450**, an enzyme that breaks down drugs, is a close call even for a very efficient future machine.
- **FeMoco**, the part of an enzyme that turns nitrogen into ammonia, gives the quantum computer more room.
- A machine scaled up from **today's** technology loses everywhere, except against one old classical projection.

!!! warning "Every quantum number here is a projection"
    No quantum computer of this size has been built. Several classical costs are extrapolations too. [Chapter 9](09-critical-evaluation.md) lists what to doubt.

## Chapters

<div class="grid cards" markdown>

-   **[1. The research problem](01-problem.md)**

    Why these molecules are hard, and the terms you need.

-   **[2. What is compared](02-comparison.md)**

    Three classical methods, three quantum algorithms, one task.

-   **[3. Break-even power](03-break-even-power.md)**

    The key equation, derived step by step with a full worked example.

-   **[4. Results](04-results.md)**

    P450, FeMoco, better algorithms, energy and carbon.

-   **[5. Practical feasibility](05-feasibility.md)**

    How far today's hardware is from the target.

-   **[6. What drives the answer](06-sensitivity.md)**

    Sensitivity analysis you can check by hand.

-   **[7. Broader implications](07-implications.md)**

    Environment, cost, science and practice.

-   **[8. Evidence](08-evidence.md)**

    Where each number comes from and how solid it is.

-   **[9. Critical evaluation](09-critical-evaluation.md)**

    Weak points, including some that the report does not discuss.

-   **[10. Logic and contribution](10-research-logic.md)**

    The whole argument on one page.

-   **[11. Further reading](11-further-reading.md)**

    Papers, maths and open questions.

</div>

## Pick a path

=== "I have 10 minutes"

    Read this page, then the [worked example](03-break-even-power.md#a-worked-example) and the [final takeaway](10-research-logic.md#final-takeaway).

=== "I am new to the topic"

    Read chapters 1 to 4 in order. You need no quantum physics. Terms with a dotted underline show their meaning when you hover over them.

=== "I want to check the work"

    Start with [Evidence](08-evidence.md), then [Critical evaluation](09-critical-evaluation.md). The input table is in [Data and evidence](../data.md) and the code is described in [Implementation](../implementation.md).

## How to read this guide

| Mark | Meaning |
| --- | --- |
| Plain text | Taken from the report or the paper named beside it |
| **Extra check** box | Calculated for this guide with the same model. Not in the report |
| Question box | Test yourself, then open it for the answer |

All results assume a qubit error rate of 0.1% and one quantum run, unless stated otherwise.
