# TASKS: tgd-stats-cli

## Task List

### Task 1: Project Init — pyproject.toml, package skeleton, .gitignore
**Description:** Initialize the Python project with pyproject.toml (click dependency), package skeleton under `src/tgd_stats_cli/`, empty test directory, and .gitignore.

**Acceptance:**
- `pip install -e .` works
- `python -m tgd_stats_cli` prints an error or placeholder
- Tests directory exists

**Verification:** `pip install -e . && python -m tgd_stats_cli --help` shows click help

**Files:**
- `pyproject.toml`
- `src/tgd_stats_cli/__init__.py`
- `src/tgd_stats_cli/__main__.py`
- `src/tgd_stats_cli/cli.py`
- `tests/__init__.py`
- `.gitignore`

---

### Task 2: Models — ProductStats and Report dataclasses
**Description:** Define the data models used throughout the tool.

**Acceptance:**
- `ProductStats` dataclass has all required fields
- `Report` dataclass has list of products + aggregate fields
- Health score calculation is implemented

**Verification:** `pytest tests/test_models.py -v` passes

**Files:**
- `src/tgd_stats_cli/models.py`
- `tests/test_models.py`

---

### Task 3: Scanner — Directory scanning and test result extraction
**Description:** Implement the scanner that walks directories, identifies tGD products, and extracts metrics.

**Acceptance:**
- Can detect products by PRD.md or src/ directory
- Extracts test results from `.pytest_cache` / JUnit XML / fallback
- Counts lines of code excluding vendored/test code
- Checks for artifact files (PRD.md, SPEC.md, TASKS.md, TEST-REPORT.md, REVIEW.md)
- Handles edge cases: empty dir, no products, missing permissions

**Verification:** Unit tests with temporary directory structures pass

**Files:**
- `src/tgd_stats_cli/scanner.py`
- `tests/test_scanner.py`

---

### Task 4: Reporter — Terminal and JSON output formatting
**Description:** Implement report formatting with colorized terminal output and JSON output.

**Acceptance:**
- `format_terminal(report)` returns colorized string with emoji indicators
- `format_json(report)` returns valid JSON
- Colors reflect health status (green ≥ 80, yellow ≥ 50, red < 50)

**Verification:** `pytest tests/test_reporter.py -v` passes

**Files:**
- `src/tgd_stats_cli/reporter.py`
- `tests/test_reporter.py`

---

### Task 5: CLI — Wire up scan, summary, json commands
**Description:** Connect models → scanner → reporter into Click CLI commands.

**Acceptance:**
- `tgd-stats scan .` works end-to-end
- `tgd-stats summary .` shows aggregate
- `tgd-stats json .` produces JSON
- `--threshold` and `--min-pass-rate` flags work and exit non-zero when violated

**Verification:** `pytest tests/test_cli.py -v` passes

**Files:**
- `src/tgd_stats_cli/cli.py`
- `tests/test_cli.py`

---

### Task 6: README.md — User documentation
**Description:** Write comprehensive README.md.

**Acceptance:**
- Installation instructions
- Quick start example
- All commands documented with examples
- Health score formula explained

**Verification:** README.md exists and is readable

**Files:**
- `README.md`

---

### Task 7: Final verification and polish
**Description:** Run full test suite, check coverage, ensure everything works end-to-end.

**Acceptance:**
- All tests pass
- Coverage ≥ 85%
- `tgd-stats scan ../` works on sibling products
- Lint passes (ruff)

**Verification:** `pytest tests/ -v --cov && ruff check src/`

---
