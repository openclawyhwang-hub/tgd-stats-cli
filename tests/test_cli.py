"""Tests for tgd_stats.cli module."""
import os
import sys
import subprocess
import json as stdjson

import pytest
from tgd_stats.cli import main, build_parser

# Path to products.json
PRODUCTS_JSON = os.path.join(os.path.dirname(__file__), "..", "..", "products.json")


def test_build_parser_list():
    """build_parser should accept 'list' subcommand."""
    parser = build_parser()
    args = parser.parse_args(["list"])
    assert args.command == "list"


def test_build_parser_status():
    """build_parser should accept 'status' subcommand."""
    parser = build_parser()
    args = parser.parse_args(["status"])
    assert args.command == "status"


def test_build_parser_timeline():
    """build_parser should accept 'timeline' subcommand."""
    parser = build_parser()
    args = parser.parse_args(["timeline"])
    assert args.command == "timeline"


def test_build_parser_json():
    """build_parser should accept 'json' subcommand."""
    parser = build_parser()
    args = parser.parse_args(["json"])
    assert args.command == "json"


def test_build_parser_default():
    """build_parser should default to 'status' when no subcommand given."""
    parser = build_parser()
    args = parser.parse_args([])
    assert args.command == "status"


def test_main_help_output():
    """main should exit 0 and show help with --help."""
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0


def test_main_list_output():
    """main should print product list."""
    out = _capture_output(["list"])
    assert "tgd-check" in out or "tgd-quickstart" in out


def test_main_status_output():
    """main should print status info."""
    out = _capture_output(["status"])
    assert "Total" in out or "Completed" in out


def test_main_timeline_output():
    """main should print timeline."""
    out = _capture_output(["timeline"])
    assert ":" in out or "build" in out.lower()


def test_main_json_output():
    """main should output valid JSON."""
    out = _capture_output(["json"])
    data = stdjson.loads(out)
    assert "total" in data
    assert "completed" in data


def _capture_output(args):
    """Capture stdout from main() with given args."""
    import io
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    try:
        main(args, products_path=PRODUCTS_JSON)
        return sys.stdout.getvalue()
    finally:
        sys.stdout = old_stdout
