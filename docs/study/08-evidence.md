---
description: The source, location and strength of every important number in the study, with references and DOIs.
---

# 8. Evidence and supporting literature

A result is only as good as its weakest input. This chapter shows how solid each one is.

## Claims and their evidence

| Claim | Evidence | Status |
| --- | --- | --- |
| P450 needs about 4.6 million qubits and 73 hours with THC | Goings et al. 2022; reproduced by our model | Theoretical, recomputed |
| The published P450 gate and qubit counts are correct | 447 rows recomputed: qubits exact, gates within 5% | **Established** |
| P450 needs 1.7 billion gates with BLISS-THC | Caesura et al. 2025, Table II | Theoretical |
| FeMoco needs 1.0 billion gates with DFTHC+SA | Low et al. 2025, Table I | Theoretical |
| P450 needs 0.49 billion gates with DFTHC+SA | Derived by us from the paper's formula | Theoretical, **not published** |
| P450 costs 4,570–36,564 core-hours with DMRG | Goings et al. 2022, Table 2 | Estimated, **disputed** |
| P450 costs 24,500–71,100 core-hours with selected CI | Koh et al. 2026, Fig. 3 | Extrapolated |
| FeMoco costs 0.58–9.7 million core-hours with selected CI | Koh et al. 2026, Fig. 3 | Extrapolated |
| FeMoco took 1,280 nodes for 1.75 hours with AFQMC | Quoted in Koh et al. 2026 | Completed run, **second-hand** |
| FeMoco would cost 4.08 billion core-hours with DMRG | Quoted in Koh et al. 2026 | Projected, **second-hand** |
| Servers draw 3.7–7.7 W per core at full load | Two SPECpower results | Measured, for **another workload** |
| A future machine could reach 1–2 mW per qubit | Fellous-Asiani et al. 2023, Sec. V G | Projected |
| Today's technology scales to about 6 W per qubit | Parker and Vermeer 2023 | Projected, "extremely rough" |
| Quantum computers of this size exist | – | **Not demonstrated** |

## The disputed P450 energies

Koh et al. repeated two smaller P450 models and found energies 31.8 and 22.1 mHa **below** the published DMRG values. Their own DMRG runs confirmed the lower values.

For this type of calculation a lower energy is a better one, and the accuracy target is 1.6 mHa. A gap of 20 to 30 mHa means that some of the older runs had probably settled on a wrong state. The report therefore shows both classical methods and does not merge them.

## The derived gate count

Low et al. give the FeMoco gate count directly. For P450 we used the formula from the same paper:

$$
T = \frac{\pi \lambda}{2 \sigma} \, C
$$

Here \(\lambda\) is the effective size of the problem, \(\sigma\) = 1 mHa is the energy error and \(C\) is the cost of one loading step.

| | \(\lambda\) | \(C\) | Result |
| --- | --- | --- | --- |
| FeMoco (test) | 43.6538 | 14,563 | 0.999 billion, matches the published value |
| P450 | 32.7923 | 9,535 | 0.49 billion |

The formula returns the published FeMoco number, which supports using it for P450. A published P450 value would still be better.

## Where the watts come from

| Input | Calculation | Weak point |
| --- | --- | --- |
| 3.7 W per core | 468 W / 128 cores, two EPYC 7713 processors | Business software, not chemistry |
| 7.7 W per core | 432 W / 56 cores, two Xeon 8280 processors | Stand-in. Goings et al. do not name their hardware |
| 1.86 kW per node | 42.2 MW / number of nodes | Node count worked out from the core count |
| 1.1 kW per node | 60% of 1.86 kW | Our assumption |

## Key references

1. **Goings et al., 2022.** Reliably assessing the electronic structure of cytochrome P450 on today's classical computers and tomorrow's quantum computers. *PNAS* 119, e2203533119. [doi:10.1073/pnas.2203533119](https://doi.org/10.1073/pnas.2203533119). Data: [doi:10.5281/zenodo.5941130](https://doi.org/10.5281/zenodo.5941130). *Used: Table 2 and the THC cost tables.*
2. **Lee et al., 2021.** Even more efficient quantum computations of chemistry through tensor hypercontraction. *PRX Quantum* 2, 030305. [doi:10.1103/PRXQuantum.2.030305](https://doi.org/10.1103/PRXQuantum.2.030305). *Used: FeMoco gate count and the surface-code cost model.*
3. **Caesura et al., 2025.** Faster quantum chemistry simulations on a quantum computer with improved tensor factorization and active volume compilation. *PRX Quantum* 6, 030337. [doi:10.1103/yngp-5fpm](https://doi.org/10.1103/yngp-5fpm). *Used: Tables II and VII of the arXiv version.*
4. **Low et al., 2025.** Fast quantum simulation of electronic structure by spectral amplification. *Physical Review X* 15, 041016. [doi:10.1103/pb2g-j9cw](https://doi.org/10.1103/pb2g-j9cw). *Used: Table I and the gate formula.*
5. **Koh et al., 2026.** The price of quantum advantage in computational chemistry. Preprint, [arXiv:2611.34889](https://arxiv.org/abs/2611.34889). *Used: Fig. 3 and Sec. III.*
6. **Fellous-Asiani et al., 2023.** Optimizing resource efficiencies for scalable full-stack quantum computers. *PRX Quantum* 4, 040319. [doi:10.1103/PRXQuantum.4.040319](https://doi.org/10.1103/PRXQuantum.4.040319). *Used: Sec. V G.*
7. **Parker and Vermeer, 2023.** Estimating the energy requirements to operate a cryptanalytically relevant quantum computer. [arXiv:2304.14344](https://arxiv.org/abs/2304.14344). *Used: power per qubit.*
8. **Cordier et al., 2025.** Scaling up to problem sizes: an environmental life cycle assessment of quantum computing. *Quantum Science and Technology* 10, 025058. [doi:10.1088/2058-9565/adc0ba](https://doi.org/10.1088/2058-9565/adc0ba). *Used: manufacturing share and the surface-code case.*
9. **Lee, S. et al., 2023.** Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry. *Nature Communications* 14, 1952. [doi:10.1038/s41467-023-37587-6](https://doi.org/10.1038/s41467-023-37587-6). *Used: caution about general claims.*
10. **Dallaire-Demers et al., 2026.** Kardashev scale quantum computing for Bitcoin mining. Preprint, [arXiv:2603.25519](https://arxiv.org/abs/2603.25519). *Used: 12 W per qubit, Sec. 5.1.*
11. **Ember and Our World in Data.** [Carbon intensity of electricity generation](https://ourworldindata.org/grapher/carbon-intensity-electricity). *Used: 2025 averages.*

The full input table, with a status for each value, is in [Data and evidence](../data.md). Software and benchmark sources are in [References](../references.md).

!!! note "Report and results page use different grids"
    The report and this guide use national averages from Ember: 28, 458 and 699 g CO~2~e/kWh. The generated [Results](../results.md) page still uses 20 and 736, a range taken from another paper. The energy values are the same, but the carbon values differ.
