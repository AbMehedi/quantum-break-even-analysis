# Architecture

The project is a small batch pipeline: inputs go in, numbers and figures come out. There is no server, database or user interface apart from this documentation site.

## Data flow

```mermaid
flowchart TD
  I[configs/inputs.yaml<br/>sourced input values] --> IN[inputs.py<br/>load and check]
  IN --> A[analysis.py<br/>result tables]
  M[model.py<br/>energy, power, carbon] --> A
  O[OpenFermion<br/>surface-code cost] --> M
  A --> L[plots.py<br/>figures]
  A --> R[scripts/run_stage1.py]
  L --> R
  A --> V[advantage.py<br/>chance of advantage]
  V --> L
  V --> R
  A --> N[notebooks/*.ipynb]
  V --> N
  L --> N
  R --> C[results/stage1/*.csv]
  R --> G[docs/images/*.png]
  R --> D[docs/results.md]
```

## Who does what

| Part | Job | Must not |
| --- | --- | --- |
| `configs/inputs.yaml` | Hold every input value | Hold calculated values |
| `inputs.py` | Load the file and check the classical entries | Calculate results |
| `model.py` | Formulas only | Read files or draw figures |
| `p450.py` | Read and recompute the published P450 tables, for the tests | Know about energy or carbon |
| `analysis.py` | Build the table behind each results-page figure | Write files or draw figures |
| `advantage.py` | Sample the ranges: chance of advantage, and the ranking | Assume a hardware power |
| `plots.py` | Draw those figures | Calculate |
| `run_stage1.py` | Write the CSV files, figures and results page | Contain input numbers |
| `notebooks/*.ipynb` | Show how each results-page figure is made | Contain its own formulas |

The results page is still written inside `run_stage1.py`, along with the accuracy-class and state-preparation tables. The study-guide figures still have their own script, which contains some input values.

## Design decisions

| Decision | Reason |
| --- | --- |
| Published data only | No compute cluster or power meter is available. Watts per core drives under 1% of the variation in the power target |
| Break-even power as the main result | It needs no guess about future quantum hardware |
| One surface-code model for all cases | Otherwise differences could come from the model, not the algorithm |
| Plain YAML, not a database | A few dozen values, easy to review in a pull request |
| Docker with a lock file | Everyone gets the same library versions |
| Generated results page | Published numbers always match the code |
