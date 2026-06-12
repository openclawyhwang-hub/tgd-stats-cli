"""CLI entry point for tgd-stats-cli."""
import os
import sys
import json
import argparse

from .stats import load_products, compute_stats, format_product_list, format_status, format_timeline


def build_parser():
    """Build the argument parser.

    Returns:
        argparse.ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        prog="tgd-stats",
        description="tGD Factory product statistics CLI",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="status",
        choices=["list", "status", "timeline", "json"],
        help="Command to run (default: status)",
    )
    return parser


def _find_products_json():
    """Find products.json relative to this file or cwd."""
    candidates = [
        os.path.join(os.path.dirname(__file__), "..", "..", "..", "products.json"),
        os.path.join(os.getcwd(), "products.json"),
    ]
    for path in candidates:
        resolved = os.path.abspath(path)
        if os.path.exists(resolved):
            return resolved
    # Default: assume running from tgd-products root
    return os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "..", "products.json")
    )


def main(argv=None, products_path=None):
    """Main entry point.

    Args:
        argv: Command-line args (default: sys.argv[1:]).
        products_path: Override path to products.json (for testing).
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    if products_path is None:
        products_path = _find_products_json()

    try:
        data = load_products(products_path)
    except FileNotFoundError:
        print(f"Error: products.json not found at {products_path}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: invalid products.json: {e}", file=sys.stderr)
        sys.exit(1)

    stats = compute_stats(data)

    if args.command == "list":
        for line in format_product_list(data):
            print(line)
    elif args.command == "status":
        print(format_status(stats))
    elif args.command == "timeline":
        for line in format_timeline(stats):
            print(line)
    elif args.command == "json":
        print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
