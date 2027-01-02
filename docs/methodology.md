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

When a paper reports node-hours, we use watts per node instead. Watts per core comes from published full-load server measurements. Each paper gets the value for its own processors where they are known; otherwise we use the general range of 3.7 to 7.7 W.

**Same accuracy.** Each classical cost gets an [accuracy class](data.md#accuracy-classes). Only methods near the 1.6 mHa target, or extrapolated or projected to it, count as baselines. The rest are shown as bounds.

## Step 2: quantum machine

OpenFermion's surface-code model turns gate and logical-qubit counts into physical qubits \(N\) and hours \(t\). It is the cost model of Lee et al. (2021), also used by Goings et al. and Low et al.

| Setting | Value |
| --- | --- |
| Surface-code cycle | 1 microsecond |
| Magic-state factories | 4, with 8 as a second case |
| Chance that the whole run fails | At most 10% |
| Qubit error rate | 0.1%, 0.01% and 0.001% |
| Phase-estimation error | 1 mHa for all gate counts |

The last row matters because a looser error needs fewer gates. The published counts for P450 and FeMoco are consistent with 1 mHa, so they can be compared directly.

## Step 3: break-even power

$$
p^{*} = \frac{E_C}{n \, t \, N}
$$

Here \(n\) is the number of times the quantum run is repeated. If the real power per physical qubit is below \(p^{*}\), quantum uses less energy.

**Full procedure.** For FeMoco we also count state preparation and repeated runs, from Berry et al. (2025). Preparation gates are added to each run, and the run is repeated twice. For a 95% confidence interval of ±1 mHa, each phase estimation is also 1.71 times longer. We derived that factor from their published total. The published preparation cost is for the 76-orbital FeMoco model only, so P450 shows repeated runs without it.

**Worked example.** Take the high end of Koh et al. for P450: 71,138 core-hours at 3.7 W is 263 kWh. The quantum machine has 3.30 million qubits and runs for 14.8 hours. So \(p^{*}\) = 263 kWh / (3.30 million × 14.8 h) = **5.4 mW per qubit**.

Cooling and power losses of the building (PUE) multiply both sides. If both machines sit in similar buildings, PUE cancels, so it is left out. Reported energies are therefore before building overhead.

## Step 4: carbon

$$
C = E \times \text{grid intensity}
$$

On the same grid, carbon gives the same winner as energy. On different grids it may not. Manufacturing carbon will be reported as a separate line, never hidden in the total.

## Step 5: uncertainty

Every uncertain input is a range, and two methods use those ranges.

**Chance of advantage.** We draw 100,000 random combinations and calculate the break-even power for each. The chance of advantage at a given hardware power is the share of combinations whose break-even power is above it. Hardware power is the axis of the chart, so we never have to guess it. Each classical method, algorithm and error rate is shown separately, because averaging them would mean guessing which one people will use.

**Ranking.** **Sobol indices** show how much of the variation in break-even power involves each input. This is variance-based sensitivity analysis from the SALib library, with 4,096 base samples and seed 42. Only here, each algorithm, error rate and classical method counts as equally likely.

**Ranges.** Core-hours and watts come from each paper. State preparation and run length come from Berry et al. and apply to FeMoco only. Decoding and reaction time runs from 10 microseconds, the usual assumption, to 63, a measured value. By default every factor in a range is equally likely. We repeat the test with two other shapes, and call a result undecided if its verdict changes. Manufacturing is not included.

## How we judge a result

| Finding | We say |
| --- | --- |
| Quantum is lower across the full range | Quantum uses less energy, under the stated assumptions |
| Classical is lower across the full range | Classical uses less energy |
| Ranges overlap | Undecided |

**Baselines** are the classical methods in [Data and evidence](data.md). Each carries a convergence label. We do not rank a finished calculation against a projected one without saying so.

## Why this approach

Predicting the power of a machine that does not exist is unreliable: published estimates differ by thousands of times. Break-even power turns the question around. It gives hardware designers a target, and it stays useful as hardware estimates change.
