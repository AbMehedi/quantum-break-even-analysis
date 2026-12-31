---
description: How the break-even targets compare with today's quantum hardware, and what would have to be built.
---

# 5. Practical feasibility

## Can existing technology do this?

**No.** No machine of this size exists. The useful question is how large the gap is, and in which direction.

| | Published experiment | Needed for P450 with BLISS-THC |
| --- | --- | --- |
| Physical qubits | 101 in one logical memory | 3.30 million |
| Code distance | 7 | 27 |
| Error per logical qubit per cycle | 0.143% | About 10^-15^ |
| Cycle time | 1.1 µs | 1 µs |
| Task | Store one logical qubit | Run 1.7 billion Toffoli gates |

The experiment is Google's surface-code result, [published in Nature](https://doi.org/10.1038/s41586-024-08449-y). It is one reference point chosen for this guide, not a survey of the best current hardware.

The cycle time is already about right. The scale and the error rate are not.

!!! example "Extra check: the model assumes better qubits than that experiment"
    Raising the code distance by 2 should make errors rarer. In the experiment, each such step reduced errors **2.14 times**. At a 0.1% error rate, our cost model assumes **10 times**.

    With 2.14 per step, reaching 10^-15^ would take a distance of roughly 81 instead of 27. Each logical qubit would then need almost nine times more physical qubits. This is a rough extrapolation, but it shows that "0.1% error rate" is a real requirement, not a description of that device.

## What would have to be built?

| Part | Why it is needed |
| --- | --- |
| Millions of qubits at a 0.1% error rate or better | Logical qubits and factories |
| Cooling to very low temperatures | Superconducting qubits work only when very cold |
| Control electronics | Every qubit must be driven and read out in each cycle |
| Decoders | Classical processors that find errors as fast as they appear |
| Magic-state factories | In the P450 example, four factories take 29% of all physical qubits |
| Hours of continuous operation | 14.8 hours for P450 and 37.3 hours for FeMoco with BLISS-THC |

All of these draw power. The break-even target must cover them **all**, not just the qubits.

## The energy budget of the whole machine

Power per qubit is hard to picture. Multiplying by the number of qubits gives the power of the full machine.

!!! example "Extra check: machine power with BLISS-THC"
    | | P450 (3.30 million qubits) | FeMoco (5.03 million qubits) |
    | --- | --- | --- |
    | **Break-even budget** | 6–37 kW, against selected CI | 66–110 kW, against AFQMC |
    | Future design, 1–2 mW | 3–7 kW | 5–10 kW |
    | Current electronics, 15–30 mW | 50–99 kW | 76–150 kW |
    | Scaled from today, 6–12 W | 20–40 MW | 30–60 MW |

    To win on P450, a machine with 3.3 million qubits, its cooling and its electronics would have to run on tens of kilowatts at most.

For scale, the full supercomputer used for the AFQMC run draws 42.2 MW. A quantum computer scaled up from today's technology would sit in the same class.

## Theory against reality

```mermaid
flowchart LR
  A["Prototypes today<br/>often hundreds of W per qubit"] --> B["Scaled from today<br/>6–12 W"]
  B --> C["Current electronics<br/>15–30 mW"]
  C --> D["Future design<br/>1–2 mW"]
```

Fellous-Asiani et al. note that existing prototypes often use hundreds of watts per qubit, although energy was not a priority when they were built. Larger machines can share some equipment among more qubits, but that may not be enough. Parker and Vermeer already extrapolate to much larger machines and still reach about 6 W.

**The gap from 6 W to 11 mW is a factor of about 500.** That is the engineering problem in one number.

## The main engineering challenges

1. **Control electronics.** They separate 1–2 mW from 15–30 mW in the same machine design.
2. **Cooling.** The 1–2 mW design assumes near-ideal cooling.
3. **Error rate.** Going from 0.1% to 0.01% raises the P450 target about seven times.
4. **Decoding speed.** Errors must be found in real time for many hours.
5. **Reliability.** The run may fail at most 10% of the time.

## How far can we trust the hardware levels?

- The 1–2 mW value was worked out for a **different error-correcting code**. The authors assume similar numbers apply to the surface code.
- Parker and Vermeer call their own 6 W estimate **extremely rough**.
- The 12 W value has **no source** in the paper it comes from. A life cycle study by Cordier et al. supports its size, with about 13 W per qubit in the surface-code case.

## Check yourself

??? question "Which is closer to its target today: cycle time, qubit count or power?"
    Cycle time. The experiment above ran at 1.1 µs and the model assumes 1 µs. Compared with that experiment, the qubit count is short by a factor of about 30,000. Even the 6 W estimate for a scaled-up machine is about 500 times above the P450 target.

??? question "Why is the power of the whole machine divided equally among the qubits?"
    It is a simplification. Cooling and control are shared, so each qubit is given an average share. It lets machines of different sizes be compared, but it assumes that power grows in step with the number of qubits.
