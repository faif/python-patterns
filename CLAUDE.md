# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
./lint.sh                          # full check (same script as the CI quality job); run before submitting a patch
python -m pytest tests patterns    # all tests and doctests, as CI runs them
python -m pytest patterns/behavioral/strategy.py    # doctests of one pattern
python -m pytest tests/behavioral/test_strategy.py::test_discount_apply_success    # single test
```

- Plain `pytest` only collects `tests/` (`testpaths`), so it skips the doctests in `patterns/`. Pass both paths.
- `addopts` in `pyproject.toml` needs `pytest-cov` and `pytest-randomly` installed. The random seed is pinned to 1234 because examples such as `patterns/other/blackboard.py` have doctest output that depends on it.
- `lint.sh` creates `.venv`, syncs it from `Pipfile.lock` with pipenv, then runs codespell, flake8, isort, black, mypy (`patterns/` only) and pytest. It checks formatting but does not fix it. To fix, run `.venv/bin/isort --profile black patterns tests` and `.venv/bin/black patterns tests`.
- After changing `Pipfile`, activate a Python 3.10 virtualenv and run `make lock` to regenerate `Pipfile.lock`.

## Configuration

- `pyproject.toml` is the active config for pytest, coverage, mypy, black and tox. `config_backup/` holds the old, unused equivalents.
- flake8 does not read `pyproject.toml`; its effective options are the flags in `lint.sh`.
- CI tests Python 3.10 to 3.14, so code must work on 3.10. The package has no runtime dependencies.

## Structure

Each module in `patterns/<category>/` is a self-contained example of one pattern; modules do not import each other. Categories are `creational`, `structural`, `behavioral`, `fundamental` and `other`, with `dependency_injection.py` at the top level. `viz/` directories hold diagram images.

Modules generally follow this layout:

1. A module docstring with starred sections: `*What is this pattern about?`, `*What does this example do?`, `*Where is the pattern used practically?`, `*References:`, `*TL;DR`. `patterns/structural/facade.py` is the detailed model, `patterns/behavioral/template.py` the short one. Add "Examples in Python ecosystem" if you know some.
2. The implementation.
3. A `main()` whose docstring is a doctest showing the example in use, and an `if __name__ == "__main__"` block that runs `doctest.testmod()`.

The doctests are part of the test suite, so changing printed output or a `__repr__` means updating them. `tests/` mirrors the categories with pytest tests, but some patterns are covered only by their doctests.

Test subdirectories have no `__init__.py`, so test file names must be unique across all of them.

## Contributing rules

- When adding or modifying a pattern, update its entry in the `README.md` tables.
- The README lists Singleton, God Object and overuse of inheritance as anti-patterns; do not add examples that promote them.
- Python 2 versions live under the `legacy` git tag.
