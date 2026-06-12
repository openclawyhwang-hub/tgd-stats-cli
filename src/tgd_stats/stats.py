"""Core statistics logic for tgd-stats-cli."""
import json
import re


def load_products(path):
    """Load product data from a JSON file.

    Args:
        path: Path to products.json file.

    Returns:
        dict with 'product_ideas' and 'completed' lists.

    Raises:
        FileNotFoundError: If the file doesn't exist.
        json.JSONDecodeError: If the file contains invalid JSON.
    """
    with open(path, "r") as f:
        return json.load(f)


def _parse_completed(entry):
    """Parse a completed entry string into structured data.

    Format: "product-name (MM:SS, MMM DD)"
    """
    match = re.match(r"^(.+?)\s+\((\d+:\d+),\s*(.+)\)$", entry)
    if match:
        return {
            "name": match.group(1).strip(),
            "time": match.group(2),
            "date": match.group(3).strip(),
        }
    return {"name": entry, "time": None, "date": None}


def compute_stats(data):
    """Compute statistics from product data.

    Args:
        data: dict with 'product_ideas' (list of str) and
              'completed' (list of str).

    Returns:
        dict with keys: total, completed, pending, completion_rate, builds
    """
    ideas = data.get("product_ideas", [])
    completed_raw = data.get("completed", [])
    total = len(ideas) + len(completed_raw)

    builds = [_parse_completed(entry) for entry in completed_raw]

    completion_rate = (len(completed_raw) / total * 100) if total > 0 else 0.0

    return {
        "total": total,
        "completed": len(completed_raw),
        "pending": len(ideas),
        "completion_rate": round(completion_rate, 1),
        "builds": builds,
    }


def format_product_list(data):
    """Format product list for display.

    Shows all completed products first (marked ✓), then pending ones.

    Args:
        data: Raw product data dict.

    Returns:
        list of formatted strings.
    """
    lines = []
    completed_names = set()
    for entry in data.get("completed", []):
        info = _parse_completed(entry)
        completed_names.add(info["name"])
        time_str = f" ({info['time']})" if info["time"] else ""
        lines.append(f"  ✓ {info['name']}{time_str}")

    for name in data.get("product_ideas", []):
        if name not in completed_names:
            lines.append(f"    {name}")

    return lines


def format_status(stats):
    """Format overall status for display.

    Args:
        stats: dict from compute_stats().

    Returns:
        Formatted string.
    """
    return (
        f"Total products:  {stats['total']}\n"
        f"Completed:       {stats['completed']}\n"
        f"Pending:         {stats['pending']}\n"
        f"Completion rate: {stats['completion_rate']}%"
    )


def format_timeline(stats):
    """Format build timeline for display.

    Args:
        stats: dict from compute_stats().

    Returns:
        list of formatted strings.
    """
    if not stats["builds"]:
        return ["No builds completed yet."]

    lines = []
    for i, build in enumerate(stats["builds"], 1):
        time_str = f" ({build['time']})" if build["time"] else ""
        date_str = f" on {build['date']}" if build["date"] else ""
        lines.append(f"  {i}. {build['name']}{time_str}{date_str}")
    return lines
