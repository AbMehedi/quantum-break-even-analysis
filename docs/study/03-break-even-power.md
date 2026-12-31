---
description: The break-even power equation derived from first principles, with every variable defined and a complete worked example.
---

# 3. The core concept: break-even power

The whole study rests on one short equation:

$$
p^{*} = \frac{E_C}{n \, N \, t}
$$

In words: take the energy of the classical run and spread it over every qubit and every hour of the quantum run. The result is the most power each qubit may draw before the quantum computer loses.

## The idea without mathematics

A petrol car uses 5 litres for a trip. You want to make the trip with a new kind of car that nobody has built. You cannot measure its consumption, but you know the trip takes it 2 hours. So it must burn **less than 2.5 litres per hour** to win.

You learned something useful about a car that does not exist. Break-even power does the same for a quantum computer.

## Every variable

| Symbol | Meaning | Unit | Where it comes from |
| --- | --- | --- | --- |
| \(H\) | Classical computing time | core-hours | Published papers |
| \(w\) | Server power divided by its cores | W per core | Server benchmarks |
| \(E_C\) | Energy of the classical run | kWh | \(H \times w\) |
| \(N\) | Physical qubits | – | Surface-code model |
| \(t\) | Duration of one quantum run | hours | Surface-code model |
| \(n\) | Number of quantum runs | – | 1 unless stated |
| \(p\) | Real power per physical qubit, with its share of cooling and control | W | Unknown |
| \(p^{*}\) | Break-even value of \(p\) | W or mW | **The result** |

## Deriving the equation

**Step 1. Energy is power multiplied by time.** For the classical computer, each core draws \(w\) watts and the job takes \(H\) core-hours:

$$
E_C = H \, w
$$

**Step 2. Do the same for the quantum computer.** \(N\) qubits at \(p\) watts each give a machine power of \(pN\). It runs for \(t\) hours, \(n\) times:

$$
E_Q = n \, p \, N \, t
$$

**Step 3. Set them equal.** At break-even neither side wins, so \(E_Q = E_C\) and \(p\) becomes \(p^{*}\):

$$
n \, p^{*} N \, t = E_C
$$

**Step 4. Solve for the unknown:**

$$
p^{*} = \frac{E_C}{n \, N \, t}
$$

**Step 5. Read it.** If real hardware draws less than \(p^{*}\) per qubit, the quantum computer uses less energy. If it draws more, the classical computer does.

??? info "Why building overhead disappears"
    A data centre spends extra energy on cooling the building and on power losses. This multiplies the energy by a factor called PUE:

    $$
    \text{PUE} \times n \, p^{*} N \, t = \text{PUE} \times E_C
    $$

    If both machines sit in similar buildings, the factor is the same on both sides and cancels. The reported energies are therefore before building overhead.

## Where do \(N\) and \(t\) come from?

Papers report logical qubits and Toffoli gates, not physical qubits and hours. The surface-code model of Lee et al., as implemented in OpenFermion, converts one into the other.

**Time.** The machine can only go as fast as it can make the special states that Toffoli gates need. With \(T\) gates, \(F\) factories, \(r\) error-correction cycles per state and a cycle time \(\tau\):

$$
t = \frac{T}{F} \, r \, \tau
$$

**Qubits.** Each logical qubit needs \(2(d+1)^2\) physical qubits, where \(d\) is the code distance. Add 50% more logical qubits for moving data around, then add the factories, with \(Q\) logical qubits and \(q_F\) physical qubits per factory:

$$
N = \lceil 1.5 \, Q \rceil \times 2(d+1)^2 + F \, q_F
$$

**Distance.** The model tries many layouts. It keeps those with at most a 10% chance that the whole run fails, then picks the one with the smallest \(N \times t\).

| Fixed setting | Value |
| --- | --- |
| Cycle time \(\tau\) | 1 microsecond |
| Factories \(F\) | 4 |
| Chance that the run fails | At most 10% |
| Qubit error rate | 0.1% in the main results |

## A worked example

**P450, selected CI at its highest cost, against BLISS-THC.** Every step can be done on a pocket calculator.

### 1. Classical energy

$$
E_C = 71{,}138 \text{ core-hours} \times 7.7 \text{ W} = 548 \text{ kWh}
$$

### 2. Quantum time

BLISS-THC needs 1.7 billion Toffoli gates. The chosen factory needs 125 cycles per state.

$$
t = \frac{1.7\times10^{9}}{4} \times 125 \times 1\,\mu\text{s} = 53{,}125 \text{ s} = 14.8 \text{ hours}
$$

### 3. Physical qubits

BLISS-THC needs 999 logical qubits, and the model picks \(d = 27\).

$$
\begin{aligned}
\text{logical qubits with routing} &= \lceil 1.5 \times 999 \rceil = 1{,}499 \\
\text{physical qubits for each} &= 2 \times 28^2 = 1{,}568 \\
\text{data area} &= 1{,}499 \times 1{,}568 = 2{,}350{,}432 \\
\text{four factories} &= 4 \times 237{,}952 = 951{,}808 \\
N &= 3{,}302{,}240
\end{aligned}
$$

### 4. Break-even power

$$
p^{*} = \frac{548 \text{ kWh}}{3.30\times10^{6} \times 14.8 \text{ h}} = 1.1\times10^{-5} \text{ kW} = 11 \text{ mW}
$$

**Result: 11 mW per physical qubit.** Hardware at 1–2 mW would win this comparison. Hardware at 15 mW would lose it.

!!! example "Extra check: why distance 27?"
    With a 0.1% qubit error rate, the model gives each logical qubit an error chance per cycle of

    $$
    0.1 \times (100 \times 0.001)^{(27+1)/2} = 10^{-15}
    $$

    There are 1,499 logical qubits and 53 billion cycles, so the data errors add up to about 8%. The factories add about 2%. The total is 9.8%, just inside the 10% limit.

## Two useful extensions

**More than one run.** Phase estimation succeeds only with a certain probability. Two runs cut \(p^{*}\) in half, and five runs cut it to a fifth.

**Different grids.** To compare carbon instead of energy, multiply each side by the intensity of its own grid, \(G_C\) or \(G_Q\). The carbon break-even power is then

$$
p^{*}_{\text{carbon}} = p^{*} \times \frac{G_C}{G_Q}
$$

If both run on the same grid, the fraction is 1 and nothing changes.

!!! example "Extra check: a grid that flips the winner"
    FeMoco against AFQMC breaks even at 13–22 mW. Put the classical run in Norway (28 g/kWh) and the quantum run in South Africa (699 g/kWh). The carbon target drops to 0.5–0.9 mW, below even the 1–2 mW future design. This formula is not in the report, but it gives the same winner as its carbon table.

## Why this concept matters

- It needs **no guess** about hardware that does not exist.
- It gives engineers **one number** to aim for.
- It **stays useful** when hardware estimates change. Only the comparison has to be updated.

Its weakness is that it hides nothing about the inputs. If \(E_C\) or \(N \times t\) is wrong, \(p^{*}\) is wrong by the same factor.

## Check yourself

??? question "An algorithm needs half the time but the same number of qubits. What happens to the break-even power?"
    It doubles. The same classical energy is spread over half as many qubit-hours.

??? question "The classical method becomes ten times faster on the same servers. What happens?"
    \(E_C\) falls ten times, so \(p^{*}\) falls ten times. The quantum hardware must be ten times more efficient to win.

??? question "Compute the target for P450 against DMRG at its lowest cost (4,570 core-hours at 3.7 W)."
    \(E_C\) = 16.9 kWh. The quantum run is the same 3.30 million qubits for 14.8 hours, or 48.7 million qubit-hours. So \(p^{*}\) = 0.35 mW. This is the lowest target in the study.
