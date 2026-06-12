"""Tests for reporter output formatting."""
import json

import pytest
from tgd_stats_cli.models import ProductStats, Report
from tgd_stats_cli.reporter import Reporter


@pytest.fixture
def sample_report():
    products = [
        ProductStats(
            name="good-product",
            test_pass=20,
            test_fail=1,
            test_skip=2,
            total_lines=500,
            file_count=15,
            has_prd=True,
            has_spec=True,
            has_tasks=True,
            has_test_report=True,
            has_review=True,
            health_score=85.0,
        ),
        ProductStats(
            name="bad-product",
            test_pass=2,
            test_fail=8,
            test_skip=0,
            total_lines=50,
            file_count=3,
            has_prd=True,
            has_spec=False,
            has_tasks=False,
            has_test_report=False,
            has_review=False,
            health_score=25.0,
        ),
    ]
    return Report(products=products)


class TestReporter:
    def test_terminal_includes_emoji(self, sample_report):
        """Terminal output includes emoji indicators."""
        output = Reporter.format_terminal(sample_report)
        assert "🔍" in output or "📊" in output or "✅" in output

    def test_terminal_includes_names(self, sample_report):
        """Terminal output includes product names."""
        output = Reporter.format_terminal(sample_report)
        assert "good-product" in output
        assert "bad-product" in output

    def test_terminal_includes_health_scores(self, sample_report):
        """Terminal output includes health scores."""
        output = Reporter.format_terminal(sample_report)
        assert "85" in output or "85.0" in output
        assert "25" in output or "25.0" in output

    def test_terminal_includes_summary(self, sample_report):
        """Terminal output includes aggregate summary section."""
        output = Reporter.format_terminal(sample_report)
        assert "Summary" in output or "summary" in output

    def test_json_output_valid(self, sample_report):
        """JSON output is valid JSON."""
        output = Reporter.format_json(sample_report)
        data = json.loads(output)
        assert "products" in data
        assert "summary" in data

    def test_json_products_list(self, sample_report):
        """JSON output contains product list with correct fields."""
        output = Reporter.format_json(sample_report)
        data = json.loads(output)
        assert len(data["products"]) == 2
        assert data["products"][0]["name"] == "good-product"
        assert data["products"][0]["health_score"] == 85.0

    def test_json_summary(self, sample_report):
        """JSON summary has correct aggregate values."""
        output = Reporter.format_json(sample_report)
        data = json.loads(output)
        summary = data["summary"]
        assert summary["total_products"] == 2
        assert summary["total_tests"] == 33  # 23 + 10
        assert summary["total_pass"] == 22  # 20 + 2
        assert summary["total_fail"] == 9  # 1 + 8

    def test_terminal_empty_report(self):
        """Terminal output handles empty report."""
        report = Report(products=[])
        output = Reporter.format_terminal(report)
        assert "No products" in output or "0" in output

    def test_json_empty_report(self):
        """JSON output handles empty report."""
        report = Report(products=[])
        output = Reporter.format_json(report)
        data = json.loads(output)
        assert data["summary"]["total_products"] == 0
