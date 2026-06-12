# SPEC: tgd-stats-cli

## Tech Stack
- **Language**: Python 3.10+
- **Testing**: pytest
- **Dependencies**: None (stdlib only)

## Architecture

```
tgd-stats-cli/
├── src/tgd_stats/
│   ├── __init__.py
│   ├── cli.py         # CLI entry points
│   └── stats.py       # Core stats logic
├── tests/
│   ├── test_cli.py
│   └── test_stats.py
├── PRD.md
├── SPEC.md
├── TASKS.md
├── README.md
├── TEST-REPORT.md
├── REVIEW.md
├── AGENTS.md
└── pyproject.toml
```

## CLI Commands

```
tgd-stats                         → Alias for `tgd-stats status`
tgd-stats list                    → List all products with status
tgd-stats status                  → Overall factory stats
tgd-stats timeline                → Build timeline
tgd-stats json                    → All stats as JSON
tgd-stats --help                  → Show help
```

## Key Components

### stats.py - Core Logic
- `load_products(path)` → Parse products.json
- `compute_stats(products)` → Return stats dict
- `format_product_list(products)` → Return formatted table
- `format_status(stats)` → Return formatted status
- `format_timeline(completed)` → Return formatted timeline

### cli.py - CLI Interface
- `main()` — Entry point, dispatches commands
- `cmd_list()` — List products
- `cmd_status()` — Show stats
- `cmd_timeline()` — Show timeline
- `cmd_json()` — Output JSON

## Testing Strategy
- Unit tests for stats.py (pure logic)
- Integration tests for CLI (invoke via subprocess)
- Mock filesystem for products.json data
