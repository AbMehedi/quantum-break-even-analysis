# Methodology

## What we compare

The unit of comparison is **one ground-state energy** of a fixed active space, with a target error of 1.6 mHa. Both sides solve the same problem. Effects outside the active space are left out on both sides.

- **Ground-state energy:** the lowest energy the molecule's electrons can have. We count the cost of computing it once, for one geometry.
- **Fixed active space:** the electrons and orbitals treated accurately, chosen in advance and the same for both sides.
- **Why the rest is left out:** both approaches would need a similar classical correction for it, and the published gate counts and core-hours cover only the active space.

**Limitation.** The 1.6 mHa error is relative to the exact answer for the active space, not for the real molecule. The result compares energy use on this core problem, not on a complete chemistry study.

A chemist usually needs the *difference* between two energies. That takes two calculations on either side, so to first order the comparison does not change.

## Step 1: classical energy

$$
E_C = \text{core-hours} \times \text{watts per core}
$$

When a paper reports node-hours, we use watts per node instead. Watts per core comes from published full-load server measurements.

## Step 2: quantum machine

OpenFermion's surface-code model turns gate and logical-qubit counts into physical qubits \(N\) and hours \(t\). It is the cost model of Lee et al. (2021), also used by Goings et al. and Low et al.

| Setting | Value |
| --- | --- |
| Surface-code cycle | 1 microsecond |
| Magic-state factories | 4 |
| Chance that the whole run fails | At most 10% |
| Qubit error rate | 0.1%, 0.01% and 0.001% |
| Phase-estimation error | 1 mHa for all gate counts |

The last row matters because a looser error needs fewer gates. The published counts for P450 and FeMoco are consistent with 1 mHa, so they can be compared directly.

## Step 3: break-even power

$$
p^{*} = \frac{E_C}{n \, t \, N}
$$

Here \(n\) is the number of times the quantum run is repeated. If the real power per physical qubit is below \(p^{*}\), quantum uses less energy.

**Worked example.** Take the high end of Koh et al. for P450: 71,138 core-hours at 7.7 W is 548 kWh. The quantum machine has 3.30 million qubits and runs for 14.8 hours. So \(p^{*}\) = 548 kWh / (3.30 million × 14.8 h) = **11 mW per qubit**.

Cooling and power losses of the building (PUE) multiply both sides. If both machines sit in similar buildings, PUE cancels, so it is left out. Reported energies are therefore before building overhead.

## Step 4: carbon

$$
C = E \times \text{grid intensity}
$$

On the same grid, carbon gives the same winner as energy. On different grids it may not. Manufacturing carbon will be reported as a separate line, never hidden in the total.

## Step 5: uncertainty

Every uncertain input is a range. We draw samples across all ranges and calculate **Sobol indices**, which show how much of the variation each input causes. The method is variance-based sensitivity analysis from the SALib library, with 4,096 base samples and seed 42.

The present ranking covers power per qubit, core-hours, watts per core, repeated runs, algorithm and qubit error rate. Cycle time and manufacturing are not included yet.

## How we judge a result

| Finding | We say |
| --- | --- |
| Quantum is lower across the full range | Quantum uses less energy, under the stated assumptions |
| Classical is lower across the full range | Classical uses less energy |
| Ranges overlap | Undecided |

**Baselines** are the classical methods in [Data and evidence](data.md). Each carries a convergence label. We do not rank a finished calculation against a projected one without saying so.

## Why this approach

Predicting the power of a machine that does not exist is unreliable: published estimates differ by thousands of times. Break-even power turns the question around. It gives hardware designers a target, and it stays useful as hardware estimates change.
