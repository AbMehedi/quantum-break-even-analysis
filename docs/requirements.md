# Requirements

## What the software must do

| ID | Requirement | Status |
| --- | --- | --- |
| F1 | Read every input from one file, with value, unit, source and status | Done |
| F2 | Reject an input that has no source, unit or valid range | To do |
| F3 | Reproduce published P450 gate and qubit counts | Done |
| F4 | Convert gates and logical qubits into physical qubits and hours | Done |
| F5 | Calculate classical energy, quantum energy and break-even power | Done |
| F6 | Calculate operational carbon on one shared grid | Done |
| F7 | Calculate carbon when the two machines use different grids | To do |
| F8 | Report manufacturing carbon separately | To do |
| F9 | Rank the inputs by influence | Done for P450, to do for FeMoco |
| F10 | Generate tables, figures and the results page with one command | Done |

## Quality rules

| ID | Rule | How we check it |
| --- | --- | --- |
| N1 | Same inputs give the same numbers | Fixed random seed and pinned libraries |
| N2 | Every number can be traced to a source | `source` and `status` fields in the input file |
| N3 | Published counts are matched within 5% | Automated tests |
| N4 | A full run stays fast on a laptop | About 10 seconds today |
| N5 | Uncertain results are shown as ranges | Reviewed before each release |

## What you need to run it

| Item | Requirement |
| --- | --- |
| Software | Git, Make, Docker with Compose. Python and all libraries are inside the image |
| System | Linux x86-64. Use WSL2 on Windows. Apple Silicon is untested |
| Disk | About 1.4 GB for the dataset, plus the Docker image |
| Memory | Tested on a laptop with 14 GB |
| GPU or cluster | Not needed |

## Constraints

- Quantum results are projections. No machine of this size exists.
- Some papers do not name their hardware, so stand-in values are needed.
- The model covers superconducting qubits with a surface code only.
