"""Tests for tgd_stats.stats module."""
import json
import pytest
from tgd_stats.stats import (
    load_products,
    compute_stats,
    format_product_list,
    format_status,
    format_timeline,
)

SAMPLE_DATA = {
    "product_ideas": [
        "tgd-docs-theme",
        "tgd-installer",
        "tgd-upgrade",
    ],
    "completed": [
        "tgd-quickstart (00:13, Jun 13)",
        "tgd-check (01:09, Jun 13)",
    ],
}


def test_load_products_returns_dict():
    """load_products should parse a JSON file and return a dict."""
    import tempfile, os
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(SAMPLE_DATA, f)
        path = f.name
    try:
        result = load_products(path)
        assert result == SAMPLE_DATA
    finally:
        os.unlink(path)


def test_load_products_file_not_found():
    """load_products should raise FileNotFoundError for missing file."""
    with pytest.raises(FileNotFoundError):
        load_products("/nonexistent/products.json")


def test_load_products_invalid_json():
    """load_products should raise json.JSONDecodeError for invalid content."""
    import tempfile, os
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("not valid json")
        path = f.name
    try:
        with pytest.raises(json.JSONDecodeError):
            load_products(path)
    finally:
        os.unlink(path)


def test_compute_stats_counts():
    """compute_stats should return correct counts."""
    stats = compute_stats(SAMPLE_DATA)
    assert stats["total"] == 5  # 3 ideas + 2 completed
    assert stats["completed"] == 2
    assert stats["pending"] == 3
    assert stats["completion_rate"] == pytest.approx(40.0)


def test_compute_stats_empty():
    """compute_stats should handle empty data."""
    empty = {"product_ideas": [], "completed": []}
    stats = compute_stats(empty)
    assert stats["total"] == 0
    assert stats["completed"] == 0
    assert stats["pending"] == 0
    assert stats["completion_rate"] == 0.0


def test_compute_stats_parses_timestamps():
    """compute_stats should extract build info from completed entries."""
    stats = compute_stats(SAMPLE_DATA)
    assert len(stats["builds"]) == 2
    assert stats["builds"][0]["name"] == "tgd-quickstart"
    assert stats["builds"][0]["time"] == "00:13"
    assert stats["builds"][0]["date"] == "Jun 13"
    assert stats["builds"][1]["name"] == "tgd-check"
    assert stats["builds"][1]["time"] == "01:09"


def test_format_product_list_includes_all():
    """format_product_list should include all products with status."""
    lines = format_product_list(SAMPLE_DATA)
    assert any("tgd-docs-theme" in l for l in lines)
    assert any("tgd-installer" in l for l in lines)
    assert any("tgd-quickstart" in l for l in lines)
    assert any("tgd-check" in l for l in lines)


def test_format_product_list_shows_status():
    """format_product_list should indicate completed vs pending."""
    lines = format_product_list(SAMPLE_DATA)
    completed_lines = [l for l in lines if "tgd-quickstart" in l]
    assert len(completed_lines) == 1
    assert "✓" in completed_lines[0] or "completed" in completed_lines[0].lower()


def test_format_status_contains_key_metrics():
    """format_status should include key metrics."""
    stats = compute_stats(SAMPLE_DATA)
    output = format_status(stats)
    assert "5" in output  # total
    assert "2" in output  # completed
    assert "40.0%" in output or "40%" in output  # rate


def test_format_timeline_ordered():
    """format_timeline should list builds in order with time info."""
    stats = compute_stats(SAMPLE_DATA)
    lines = format_timeline(stats)
    assert len(lines) == 2
    assert "00:13" in lines[0] or "00:13" in lines[1]


def test_format_timeline_empty():
    """format_timeline should handle no completed builds."""
    empty = {"product_ideas": ["foo"], "completed": []}
    stats = compute_stats(empty)
    lines = format_timeline(stats)
    assert len(lines) == 1  # "no builds yet" message
