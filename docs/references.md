# References

**Checked** shows what we read for the numbers used here: *yes* = the relevant passage in the original, *no* = known only through another source.

## Classical chemistry cost

| Reference | Checked |
| --- | --- |
| Goings, J. J. et al. (2022). Reliably assessing the electronic structure of cytochrome P450 on today's classical computers and tomorrow's quantum computers. *PNAS* 119, e2203533119. [doi](https://doi.org/10.1073/pnas.2203533119) · [data](https://zenodo.org/record/5941130) | Yes, arXiv version |
| Koh, H., Gratsea, K., Zhang, H. & Otten, M. (2026). The price of quantum advantage in computational chemistry. [arXiv:2611.34889](https://arxiv.org/abs/2611.34889), preprint | Yes |
| Zhai, H. et al. (2026). Classical solution of the FeMo-cofactor model to chemical accuracy and its implications. *Science Advances* 12, eaeg7106. [doi](https://doi.org/10.1126/sciadv.aeg7106) · [arXiv:2601.04621](https://arxiv.org/abs/2601.04621) | Yes, arXiv version |
| Menczer, A. et al. (2024). Parallel implementation of the density matrix renormalization group method achieving a quarter petaFLOPS performance on a single DGX-H100 GPU node. *J. Chem. Theory Comput.* 20, 8397–8404. [doi](https://doi.org/10.1021/acs.jctc.4c00903) | Yes, arXiv version |
| Brower, C. et al. (2026). Mixed-precision ab initio tensor network state methods adapted for NVIDIA Blackwell technology via emulated FP64 arithmetic. *J. Chem. Theory Comput.* [doi](https://doi.org/10.1021/acs.jctc.6c00203) | Yes, arXiv version. No usable run time |
| Shang, H. et al. (2026). Closing the FeMo-cofactor "quantum-advantage" gap with exascale supercomputers. *SC26*, 39–50 (neural net + AFQMC). [News report](https://www.supercomputing.news/hpc/gordon-bell-prize-2026-femoco-lineshine) | No |

## Quantum algorithms

| Reference | Checked |
| --- | --- |
| Lee, J. et al. (2021). Even more efficient quantum computations of chemistry through tensor hypercontraction. *PRX Quantum* 2, 030305. [doi](https://doi.org/10.1103/PRXQuantum.2.030305) | Yes |
| Caesura, A. et al. (2025). Faster quantum chemistry simulations on a quantum computer. [arXiv:2501.06165](https://arxiv.org/abs/2501.06165) | Yes |
| Low, G. H. et al. (2025). Fast quantum simulation of electronic structure by spectrum amplification. [arXiv:2502.15882](https://arxiv.org/abs/2502.15882) | Yes |
| Berry, D. W. et al. (2025). Rapid initial-state preparation for the quantum simulation of strongly correlated molecules. *PRX Quantum* 6, 020327. [doi](https://doi.org/10.1103/PRXQuantum.6.020327) · [arXiv:2409.11748](https://arxiv.org/abs/2409.11748) | Yes, arXiv version |

## Power, energy and carbon

| Reference | Checked |
| --- | --- |
| Fellous-Asiani, M. et al. (2023). Optimizing resource efficiencies for scalable full-stack quantum computers. *PRX Quantum* 4, 040319. [doi](https://doi.org/10.1103/PRXQuantum.4.040319) | Yes |
| Parker, E. & Vermeer, M. J. D. (2023). Estimating the energy requirements to operate a cryptanalytically relevant quantum computer. RAND working paper. [arXiv:2304.14344](https://arxiv.org/abs/2304.14344) | Yes |
| Saadatmand, S. N. et al. (2026). Superconducting qubits in the millions: the potential and limitations of modularity. *Physical Review Applied*. [doi](https://doi.org/10.1103/k3d5-v43c) · [arXiv:2406.06015](https://arxiv.org/abs/2406.06015) | Power section and results table, arXiv version 3 |
| Acharya, R. et al. (2024). Quantum error correction below the surface code threshold. *Nature*. [doi](https://doi.org/10.1038/s41586-024-08449-y) · [arXiv:2408.13687](https://arxiv.org/abs/2408.13687) | Cycle time and decoder latency only, arXiv version |
| Dallaire-Demers, P.-L. et al. (2026). Kardashev scale quantum computing for Bitcoin mining. [arXiv:2603.25519](https://arxiv.org/abs/2603.25519), preprint | Yes |
| Cordier, S., Thibault, K., Arpin, M.-L. & Amor, B. (2025). Scaling up to problem sizes: an environmental life cycle assessment of quantum computing. *Quantum Sci. Technol.* 10, 025058. [doi](https://doi.org/10.1088/2058-9565/adc0ba) | Yes, arXiv version |
| Lannelongue, L., Grealey, J. & Inouye, M. (2021). Green Algorithms: quantifying the carbon footprint of computation. *Adv. Sci.* 8, 2100707. [doi](https://doi.org/10.1002/advs.202100707) | Yes, arXiv version |
| Schilter, O., Schwaller, P. & Laino, T. (2024). Balancing computational chemistry's potential with its environmental impact. *Green Chem.* 26, 8669–8679. [doi](https://doi.org/10.1039/D4GC01745E) | No |
| Ember, via Our World in Data. [Carbon intensity of electricity](https://ourworldindata.org/grapher/carbon-intensity-electricity) | Yes |

## Hardware data

- Latif, I. et al. (2025). Single-node power demand during AI training: measurements on an 8-GPU NVIDIA H100 system. *IEEE Access* 13, 61740–61747. [arXiv:2412.08602](https://arxiv.org/abs/2412.08602)
- SPECpower_ssj2008, [2022 Q4 results](https://www.spec.org/power_ssj2008/results/res2022q4/): EPYC 9654 servers
- SPECpower_ssj2008: [EPYC 7713 server](https://www.spec.org/power_ssj2008/results/res2021q1/power_ssj2008-20210221-01064.html), [Xeon 8280 server](https://www.spec.org/power_ssj2008/results/res2019q2/power_ssj2008-20190409-00952.html)
- TOP500: [Improv](https://www.top500.org/system/180225), [June 2026 list](https://top500.org/lists/top500/2026/06/)
- Argonne LCRC: [Improv hardware](https://docs.lcrc.anl.gov/improv/hardware-overview-improv/)

## Software

[OpenFermion](https://quantumai.google/openfermion) · [SALib](https://salib.readthedocs.io) · [PySCF](https://pyscf.org) · [block2](https://block2.readthedocs.io) · [Zensical](https://zensical.org)
