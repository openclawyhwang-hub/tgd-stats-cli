# tgd-stats-cli

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

**tgd-stats-cli** — Analyze tGD product directories and report health metrics.

Scan all your tGD products in one command: test pass rates, code size, documentation compliance, and an overall health score from 0–100.

---

## Quick Start

```bash
pip install tgd-stats-cli

# Scan a directory of tGD products
tgd-stats scan /path/to/tgd-products/

# Get an aggregate summary
tgd-stats summary /path/to/tgd-products/

# Output as JSON (for CI / programmatic use)
tgd-stats report-json /path/to/tgd-products/
```

## Installation

```bash
pip install tgd-stats-cli
```

Or from source:

```bash
git clone https://github.com/openclawyhwang-hub/tgd-stats-cli.git
cd tgd-stats-cli
pip install -e .
```

## Usage

### `tgd-stats scan <directory> [options]`

Scan a directory of tGD products and print a colorized health report.

```
$ tgd-stats scan ~/dev/tgd-products/

🔍 tGD Stats Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✅ tgd-quickstart
     Health:   100/100
     Tests:    7 passed, 0 failed, 0 skipped
     Code:     1082007 lines in 2447 files
     Docs:     PRD ✅ | SPEC ✅ | TASKS ✅ | TEST-REPORT ✅ | REVIEW ✅

  ✅ tgd-skill-scaffold
     Health:   100/100
     Tests:    16 passed, 0 failed, 0 skipped
     Code:     4859 lines in 94 files
     Docs:     PRD ✅ | SPEC ✅ | TASKS ✅ | TEST-REPORT ✅ | REVIEW ✅

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Summary
  Products:    4
  Total tests: 120 (120 passed, 0 failed)
  Avg health:  92.5/100
```

**Options:**
| Flag | Description |
|------|-------------|
| `--threshold, -t <0-100>` | Fail (exit non-zero) if any product's health score is below this |
| `--min-pass-rate, -p <0.0-1.0>` | Fail if any product's test pass rate is below this |
| `--verbose, -v` | Show additional detail per product |

### `tgd-stats summary <directory>`

Print a concise aggregate summary.

```
$ tgd-stats summary ~/dev/tgd-products/
📊 tGD Stats — Summary
━ 40
  Products:      4
  Total tests:   120
  Passed:        120
  Failed:        0
  Avg health:    92.5/100
```

### `tgd-stats report-json <directory>`

Output the full report as JSON (suitable for CI pipelines).

```bash
$ tgd-stats report-json ~/dev/tgd-products/ > report.json
$ cat report.json | jq '.summary'
{
  "total_products": 4,
  "total_tests": 120,
  "total_pass": 120,
  "total_fail": 0,
  "avg_health": 92.5
}
```

## CI Integration

Use `--threshold` in CI pipelines to enforce minimum quality:

```yaml
# GitHub Actions example
- name: Check tGD product health
  run: tgd-stats scan ./products --threshold 70
```

This exits with code 1 if any product scores below 70.

## Health Score

The health score (0–100) is calculated from three factors:

| Factor | Weight | Description |
|--------|--------|-------------|
| Test pass rate | 30% | Ratio of passed to total tests |
| Documentation | 30% | Presence of PRD.md, SPEC.md, TASKS.md, TEST-REPORT.md, REVIEW.md |
| Code health | 40% | Has `src/` directory, has `tests/` directory, reasonable code volume |

## How It Works

1. **Detection**: Walks the given directory; identifies products by the presence of `PRD.md`
2. **Test results**: Reads pytest cache (`.pytest_cache/v/cache/nodeids` + `lastfailed`), with JUnit XML fallback
3. **Line count**: Recursively counts non-binary files, excluding hidden directories and cache
4. **Compliance**: Checks for tGD artifact files
5. **Report**: Formats results as colorized terminal output or JSON

## Requirements

- Python 3.10+

## License

MIT

## Contributing

1. Fork the repo
2. Create a feature branch
3. Write tests (TDD: RED → GREEN → REFACTOR)
4. Submit a PR

## Related Products

- [tgd-quickstart](https://github.com/openclawyhwang-hub/tgd-quickstart) — One-command tGD project scaffolding
- [tgd-check](https://github.com/openclawyhwang-hub/tgd-check) — Validate tGD product structure
- [tgd-skill-scaffold](https://github.com/openclawyhwang-hub/tgd-skill-scaffold) — Scaffold new tGD skills
