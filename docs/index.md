# Quantum break-even analysis

**Question:** which way of solving a hard chemistry problem uses less energy and emits less carbon: today's classical methods, or a future fault-tolerant quantum computer?

## The idea in one minute

Nobody knows how much power a large quantum computer will draw, because none has been built. So we ask a question we can answer: **how little power would it have to draw to use less energy than a classical computer on the same problem?**

The classical computer's energy becomes the quantum computer's energy budget. Spread that budget over the whole quantum run and all its qubits, and you get the **break-even power per qubit**.

**Example: P450, using the most expensive classical estimate**

| Step | Value |
| --- | --- |
| Energy the classical computer uses | 263 kWh |
| Time the quantum computer needs | 14.8 hours |
| Power the whole quantum machine may draw | 263 kWh ÷ 14.8 h = 17.8 kW |
| Physical qubits sharing that power | 3.3 million |
| **Break-even power per qubit** | 17.8 kW ÷ 3.3 million = **5.4 mW** |

- **Below 5.4 mW per qubit:** the quantum computer uses less energy.
- **At 5.4 mW:** both use the same energy.
- **Above 5.4 mW:** the classical computer uses less energy.

"Power per qubit" means the power of the complete machine, including cooling and control electronics, divided by its number of physical qubits. It is not the power used by the qubit itself. A higher break-even power is an easier target for quantum hardware.

```mermaid
flowchart LR
  A[Published classical<br/>computing time] --> B[Classical energy]
  C[Published quantum<br/>gate and qubit counts] --> D[Qubits and hours]
  B --> E[Break-even power<br/>per qubit]
  D --> E
  E --> F{Real hardware<br/>below this?}
  F -->|yes| G[Quantum uses less energy]
  F -->|no| H[Classical uses less energy]
```

## The answer so far

Preliminary. Assumes 0.1% qubit error, the BLISS-THC algorithm and one run. Only classical methods near the 1.6 mHa accuracy target are used.

| Problem | Break-even power per qubit | Reading |
| --- | --- | --- |
| P450 (drug metabolism enzyme) | 1.9 to 5.4 mW | Quantum needs very efficient hardware |
| FeMoco (nitrogen fixation), all current methods | 11 to 190 mW | A more reachable target |
| FeMoco, best-supported method (Zhai 2026) | 97 to 130 mW | Completed runs, but not the cheapest |

One perfect run is optimistic. With state preparation and 95% confidence, the FeMoco targets fall by about four times, to 2.7 mW at the strictest. See [Results](results.md#what-do-state-preparation-and-repeated-runs-change).

With those costs included, quantum uses less FeMoco energy in over 99% of sampled cases at 1 to 2 mW per qubit, and in none at 6 to 12 W. In between it is undecided. See [How likely is a quantum advantage?](results.md#how-likely-is-a-quantum-advantage)

For comparison, published hardware estimates run from **1 to 2 mW** (optimistic future design) to **6 to 12 W** (scaled from today's machines). That gap of several thousand times decides the answer. See [Discussion](discussion.md).

## Scope

| In scope | Out of scope |
| --- | --- |
| Published data only | Measuring power ourselves |
| P450 and FeMoco | Other molecules, batteries, catalysts |
| Energy, break-even power and carbon | Price and purchase cost |
| Calculations that run on a laptop | Rerunning large simulations |

The comparison applies only where a classical answer is within reach. See [When classical computers reach their limit](discussion.md#when-classical-computers-reach-their-limit).

## What this project contributes

1. A break-even target in **energy and carbon**. The closest study, [Koh et al. (2026)](https://arxiv.org/abs/2611.34889), gives price and time only.
2. Classical methods and quantum algorithms compared on one consistent model.
3. The chance of a quantum advantage at each hardware power, and a ranking of which assumptions matter most.
4. Open code and an input table where every number has a source and a status.

## Where to go next

- **Want the full story?** The [Study guide](study/index.md) explains everything step by step, with worked examples.
- **New here?** Read [Background](background.md), then [Methodology](methodology.md).
- **Writing code?** Read [Architecture](architecture.md), [Implementation](implementation.md), then the [Roadmap](roadmap.md).
- **Checking a number?** Go to [Data and evidence](data.md).
- **Running it?** Follow [Development](development.md).
