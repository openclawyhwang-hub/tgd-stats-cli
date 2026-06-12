# SPEC: tgd-stats-cli

## Tech Stack
- **Language**: Python 3.10+
- **CLI Framework**: Click
- **Testing**: pytest with coverage
- **Linting**: ruff
- **Packaging**: pip-installable via `pyproject.toml`

## Architecture

```
tgd-stats-cli/
├── src/
│   └── tgd_stats_cli/
│       ├── __init__.py          # Package init, version
│       ├── __main__.py          # python -m entry point
│       ├── cli.py               # Click CLI definitions
│       ├── scanner.py           # Product directory scanning logic
│       ├── reporter.py          # Report formatting (terminal, JSON)
│       └── models.py            # Data models (ProductStats, Report)
├── tests/
│   ├── test_cli.py              # CLI command tests
│   ├── test_scanner.py          # Scanner logic tests
│   └── test_reporter.py         # Reporter tests
├── pyproject.toml               # Build config
└── README.md
```

## CLI Commands

### `tgd-stats scan <directory> [options]`
Scan a tGD products directory and print a health report.

**Arguments:**
- `directory`: Directory containing tGD product subdirectories (required)

**Options:**
- `--threshold`, `-t`: Minimum health score (0-100). Exit non-zero if any product below this.
- `--min-pass-rate`, `-p`: Minimum test pass rate 0.0-1.0. Exit non-zero if below this.
- `--verbose`, `-v`: Include detailed per-product breakdown

### `tgd-stats summary <directory>`
Print aggregate summary across all products.

### `tgd-stats json <directory>`
Output report as JSON (to stdout).

## Key Components

### Scanner
- Walks the given directory looking for tGD product subdirectories
- Detects a product by the presence of PRD.md or a `src/` directory
- Extracts test results from `.pytest_cache` or `pytest` JUnit XML (`pytest.xml`)
- Counts lines of code in `src/` directories (excludes vendored/test code)
- Checks for required artifact files (PRD.md, SPEC.md, TASKS.md, TEST-REPORT.md, REVIEW.md)
- Returns a list of `ProductStats` objects

### Reporter
- Formats `ProductStats` into terminal-readable output with color
- Uses ANSI colors (green/yellow/red) for pass/fail indicators
- Emoji: ✅ ⚠️ ❌ for compliance status
- JSON mode: `json.dumps()` with indentation

### Models

```python
@dataclass
class ProductStats:
    name: str
    test_pass: int
    test_fail: int
    test_skip: int
    total_lines: int
    file_count: int
    has_prd: bool
    has_spec: bool
    has_tasks: bool
    has_test_report: bool
    has_review: bool
    health_score: float  # 0-100

@dataclass
class Report:
    products: list[ProductStats]
    total_products: int
    avg_health: float
    total_tests: int
    total_pass: int
```

### Health Score Algorithm
- Test pass rate (30% weight): `pass_rate = pass / max(total, 1)`
- Documentation compliance (30% weight): count of existing artifacts / total artifacts
- Code health (40% weight): presence of `tests/` directory, reasonable file count, etc.
- Score = weighted average * 100, capped at [0, 100]

## Testing Strategy
- **Unit tests**: Test scanner with mock directory structures, test reporter formatting
- **CLI tests**: Test each command's argument parsing, output format, exit codes
- **Integration tests**: Test with real tGD product directories (tgd-skill-scaffold, tgd-check)
- **Coverage target**: ≥ 85%

---

## Sign-off
- [ ] **DEV**: TBD
- [ ] **QA**: TBD
