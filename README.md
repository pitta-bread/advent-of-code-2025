# Advent of Code 2025

This repository contains my solutions for Advent of Code 2025, implemented in Python. Each day's solution is placed in the `src/advent_of_code_2025` package and test cases live under the `tests` directory.

**Quick links**

- **Project:** [src/advent_of_code_2025](src/advent_of_code_2025)
- **Tests:** [tests](tests)
- **Example inputs / puzzle inputs:** [assets](assets)
- **License:** [LICENSE](LICENSE)

## Days currently solved

- [x] Day 1: [Solution](src/advent_of_code_2025/day_1.py), [Tests](tests/test_day_1.py)
- [ ] Day 2

## Requirements

- Python 3.12 or later
- pip (or a PEP 517-compatible installer)

Recommended: create an isolated virtual environment for development.

## Setup

1. Use `uv` to sync dependencies into the active environment and manage runs:

```bash
uv sync
```

This will ensure dependencies declared in `pyproject.toml` are installed and that you can run project commands with `uv run`.

## Running solutions

The project exposes a console script entrypoint called `solve` (defined in `pyproject.toml`). Use `uv run` to execute the CLI:

```bash
uv run solve --day=1 --part=1
```

```bash
python -m advent_of_code_2025.main --day=1 --part=1
```

Check the CLI help for available options:

```bash
uv run solve --help
```

## Project structure

- `src/advent_of_code_2025/` — package containing solution modules and the CLI (`main.py`).
- `assets/` — example inputs and puzzle inputs for each day (e.g. `day_1_input.txt`).
- `tests/` — unit tests for selected days.
- `pyproject.toml` — project metadata and build configuration.
- `LICENSE` — project license.

## Tests

Run the test suite with `pytest`:

```bash
uv run pytest
```

The `pyproject.toml` includes pytest configuration that enables CLI logging during tests.

## Development notes and conventions

- Solutions for each day are implemented in `src/advent_of_code_2025/day_<n>.py`.
- Keep functions small and testable. Add unit tests under `tests/` for any parsing and logic that benefit from regression checks.
- Store example and actual puzzle inputs in `assets/` to make it easy to reproduce answers locally.

## License

This project is licensed under the terms in the `LICENSE` file.

---
