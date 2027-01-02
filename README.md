# Quantum break-even analysis

Which way of solving a hard chemistry problem uses less energy and emits less carbon: today's classical methods, or a future fault-tolerant quantum computer? Start with [docs/index.md](docs/index.md); the coding tasks are in [docs/roadmap.md](docs/roadmap.md).

## Quick start

You need Git, Make and Docker with Compose. On Windows, use WSL2.

```bash
make build   # build the image (first time only, or when requirements.lock changes)
make test    # check that every library works
make data    # download the P450 dataset, about 600 MB
make results # recompute the figures and docs/results.md
make shell   # work inside the container
make docs    # preview the documentation at http://localhost:8001
```

Your files are mounted into the container, so edit them with your normal editor. No rebuild is needed for code changes.

## Important commands

The documentation server does not start by itself after a reboot. Run these from the project folder:

```bash
docker compose up -d docs      # start it in the background at http://localhost:8001
docker compose ps docs         # check whether it is running
docker compose logs -f docs    # follow its log (Ctrl+C leaves the server running)
docker compose stop docs       # stop it
```

## Working together

1. Update: `git switch main && git pull`
2. Branch: `git switch -c short-description`
3. Commit, run `make test`, push, and open a pull request.

- **Adding a library:** edit `requirements.txt`, run `make lock` then `make build`, and commit both requirements files.
- **Data and results stay out of Git.** Everyone runs `make data`, which verifies the checksum.
- **Every input number needs a source and date**, kept in `configs/`.

## Layout

| Path | Contents |
| --- | --- |
| `docs/`, `zensical.toml` | Documentation site |
| `src/qbreakeven/` | Project code |
| `configs/` | Sourced input values |
| `scripts/` | Command-line steps |
| `tests/` | Tests |
| `archive/` | Superseded documents, local only |
| `data/`, `results/` | Local only, recreated with `make` |

On Apple Silicon the image runs under x86 emulation, which is slower and has not been tested.

## License

[MIT](LICENSE). The P450 dataset is not included here; it is published by its authors under CC-BY-4.0 ([Zenodo 5941130](https://zenodo.org/record/5941130)).
