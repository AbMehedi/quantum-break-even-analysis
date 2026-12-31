# Architecture

The project is a small batch pipeline: inputs go in, numbers and figures come out. There is no server, database or user interface apart from this documentation site.

## Data flow today

```mermaid
flowchart TD
  I[configs/inputs.yaml<br/>sourced input values] --> R[scripts/run_stage1.py]
  Z[data/raw<br/>P450 dataset] --> P[p450.py<br/>reads cost tables]
  P --> R
  M[model.py<br/>energy, power, carbon] --> R
  O[OpenFermion<br/>surface-code cost] --> M
  R --> C[results/stage1/*.csv]
  R --> G[docs/images/*.png]
  R --> D[docs/results.md]
```

## Who does what

| Part | Job | Must not |
| --- | --- | --- |
| `configs/inputs.yaml` | Hold every input value | Hold calculated values |
| `model.py` | Formulas only | Read files or draw figures |
| `p450.py` | Read and recompute the published P450 tables | Know about energy or carbon |
| `run_stage1.py` | Connect the parts and write outputs | Contain input numbers |

`run_stage1.py` breaks its own rule today: it does calculation, plotting and page writing in one file, and the core-hour limits for the sensitivity run are typed into it.

## Planned structure

```mermaid
flowchart LR
  Y[inputs.yaml] --> IN[inputs.py<br/>load and check]
  IN --> AN[analysis.py<br/>build result tables]
  P[p450.py] --> AN
  M[model.py] --> AN
  AN --> S[sensitivity.py]
  AN --> PL[plots.py]
  S --> PL
  AN --> RE[report.py]
  S --> RE
  PL --> F[figures]
  RE --> T[results page and CSV]
```

The run script then becomes a short list of calls. The steps are in the [Roadmap](roadmap.md).

## Design decisions

| Decision | Reason |
| --- | --- |
| Published data only | No compute cluster or power meter is available. For P450, watts per core drives under 1% of the variation |
| Break-even power as the main result | It needs no guess about future quantum hardware |
| One surface-code model for all cases | Otherwise differences could come from the model, not the algorithm |
| Plain YAML, not a database | A few dozen values, easy to review in a pull request |
| Docker with a lock file | Everyone gets the same library versions |
| Generated results page | Published numbers always match the code |
