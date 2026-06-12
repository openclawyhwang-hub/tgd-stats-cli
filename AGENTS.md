# AGENTS.md - tgd-stats-cli

tgd-stats-cli is a CLI tool that analyzes tGD product data and reports key metrics — completed products, timing stats, and project status.

## Key Files
- `PRD.md` — Product requirements
- `SPEC.md` — Technical specification
- `TASKS.md` — Task breakdown
- `README.md` — User documentation
- `TEST-REPORT.md` — Test results
- `REVIEW.md` — Code review
- `src/tgd_stats/` — Main package source
- `tests/` — Test suite

## Technology
- Python 3.10+
- pytest for testing
- No external dependencies beyond stdlib

## Build & Test
```bash
cd /Users/elon/dev/tgd-products/tgd-stats-cli
python -m pytest tests/ -v
```
