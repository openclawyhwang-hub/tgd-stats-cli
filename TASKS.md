# TASKS: tgd-stats-cli

## Task 1: Project scaffolding
- **Files**: `pyproject.toml`, `src/tgd_stats/__init__.py`, `tests/__init__.py`
- **Actions**: Create project structure with pyproject.toml, package init, tests init
- **Verify**: `python -c "import tgd_stats; print(tgd_stats.__version__)"` succeeds

## Task 2: Core stats module
- **Files**: `src/tgd_stats/stats.py`, `tests/test_stats.py`
- **Actions**: Implement `load_products()`, `compute_stats()` with TDD
- **Verify**: `pytest tests/test_stats.py -v` passes

## Task 3: Formatters
- **Files**: `src/tgd_stats/stats.py` (add formatters), `tests/test_stats.py` (extend)
- **Actions**: Implement `format_product_list()`, `format_status()`, `format_timeline()`
- **Verify**: `pytest tests/test_stats.py -v` passes

## Task 4: CLI entry point
- **Files**: `src/tgd_stats/cli.py`, `tests/test_cli.py`, `pyproject.toml` (add scripts)
- **Actions**: Implement CLI with argparse, subcommands, wire up to stats module
- **Verify**: `python -m tgd_stats.cli --help` works

## Task 5: Integration test and full verification
- **Files**: `tests/test_cli.py`
- **Actions**: End-to-end CLI tests via subprocess
- **Verify**: `pytest tests/ -v` all pass, exit 0

## Task 6: Documentation
- **Files**: `README.md`
- **Actions**: Write comprehensive README with install, usage, examples
- **Verify**: README covers all commands with examples

## Task 7: Code review and quality
- **Files**: `REVIEW.md`, `TEST-REPORT.md`
- **Actions**: Run linter, write review report
- **Verify**: All checks pass
