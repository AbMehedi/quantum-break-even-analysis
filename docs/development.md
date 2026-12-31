# Development

## First setup

You need Git, Make and Docker with Compose. On Windows, use WSL2.

```bash
make build     # build the image
make data      # download the dataset, 570 MB
make test      # all tests should pass
make results   # recompute everything
make docs      # this site at http://localhost:8001
```

Edit files with your normal editor. Rebuild only when `requirements.lock` changes.

## Reproduce the published results

1. Check out the commit or release you want.
2. Run the setup commands above.
3. Run `git diff docs/results.md`. No difference means you got the same numbers.

`make results` writes:

| Output | Contents |
| --- | --- |
| `results/stage1/machines.csv` | Qubits and hours for each algorithm |
| `results/stage1/breakeven.csv` | Break-even power for each classical method |
| `results/stage1/p450_ladder.csv` | Break-even power against problem size |
| `results/stage1/sensitivity_p450.csv` | Influence of each input |
| `docs/results.md`, `docs/images/` | Results page and figures |

Three things keep runs repeatable: libraries pinned in `requirements.lock`, a fixed random seed (42), and a dataset checksum.

## Daily workflow

```bash
git switch main && git pull
git switch -c short-description
# edit, then:
make test
git commit -am "Say what changed and why"
git push -u origin short-description   # then open a pull request
```

- Keep `main` working. Merge only when tests pass.
- One topic per pull request.
- If results change, commit the new results page and say why it changed.
- Never commit `data/` or `results/`.

## Adding a library

Edit `requirements.txt`, run `make lock`, then `make build`. Commit both requirements files.

## Code style

- Put units in names: `classical_kwh`, `watts_per_qubit`, `error_mha`.
- Keep formulas in `model.py`, free of files and plots.
- Never type an input number into code. Put it in `configs/inputs.yaml` with a source.
- Use type hints and a one-line docstring on public functions.
- Test every new formula against a hand calculation or a published value.
