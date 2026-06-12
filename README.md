# tgd-stats-cli 📊

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**tGD Factory product statistics CLI** — A command-line tool that reads tGD Factory product data and reports key metrics: completed products, time tracking, and project status.

## Quick Start

```bash
# Clone and run
git clone https://github.com/openclawyhwang-hub/tgd-stats-cli.git
cd tgd-stats-cli
python3 -m tgd_stats.cli status
```

Or install it:

```bash
# Install with pip (editable mode for development)
pip install -e .
tgd-stats status
```

## Usage

### List all products (completed + pending)

```bash
tgd-stats list
```

Output:
```
  ✓ tgd-quickstart (00:13)
  ✓ tgd-check (01:09)
  ✓ tgd-skill-scaffold (02:09)
    tgd-docs-theme
    tgd-installer
    tgd-upgrade
    ...
```

### Show overall statistics

```bash
tgd-stats status
```

Output:
```
Total products:  20
Completed:       3
Pending:         17
Completion rate: 15.0%
```

### Show build timeline

```bash
tgd-stats timeline
```

Output:
```
  1. tgd-quickstart (00:13) on Jun 13
  2. tgd-check (01:09) on Jun 13
  3. tgd-skill-scaffold (02:09) on Jun 13
```

### Output raw JSON

```bash
tgd-stats json
```

Output:
```json
{
  "total": 20,
  "completed": 3,
  "pending": 17,
  "completion_rate": 15.0,
  "builds": [
    {
      "name": "tgd-quickstart",
      "time": "00:13",
      "date": "Jun 13"
    }
  ]
}
```

Use with `jq` for further processing:

```bash
tgd-stats json | jq '.completion_rate'
```

### Help

```bash
tgd-stats --help
```

## Commands

| Command      | Description                          |
|-------------|--------------------------------------|
| `list`      | List all products with status        |
| `status`    | Show overall factory statistics      |
| `timeline`  | Show build timeline                  |
| `json`      | Output all stats as JSON             |
| *(default)* | Alias for `status`                  |

## How It Works

tgd-stats-cli reads the `products.json` file produced by the tGD Product Factory and computes statistics. It works with the standard file format:

```json
{
  "product_ideas": ["product-a", "product-b"],
  "completed": ["product-a (00:15, Jun 13)"]
}
```

Completed entries follow the format: `product-name (MM:SS, MMM DD)`

## Requirements

- Python 3.9+
- No external dependencies (stdlib only)

## Development

```bash
# Clone and install in editable mode
git clone https://github.com/openclawyhwang-hub/tgd-stats-cli.git
cd tgd-stats-cli
pip install -e .

# Run tests
python3 -m pytest tests/ -v

# Run without installing
PYTHONPATH=src python3 -m tgd_stats.cli status
```

## Data Source

By default, tgd-stats-cli looks for `products.json` in:
1. The parent directory of the project (tgd-products root)
2. The current working directory

You can also set custom paths by modifying the source.

## License

MIT
