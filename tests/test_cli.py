"""Tests for CLI commands."""
import json
import tempfile
from pathlib import Path
from click.testing import CliRunner

import pytest
from tgd_stats_cli.cli import cli


@pytest.fixture
def temp_dir():
    """Create a temp dir with a mock product for CLI testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        base = Path(tmpdir)

        p1 = base / "tgd-test-product"
        p1.mkdir()
        (p1 / "PRD.md").write_text("# PRD\n")
        (p1 / "SPEC.md").write_text("# SPEC\n")
        (p1 / "TASKS.md").write_text("# Tasks\n")
        (p1 / "TEST-REPORT.md").write_text("# Tests\n")
        (p1 / "REVIEW.md").write_text("# Review\n")
        (p1 / "src").mkdir()
        (p1 / "src" / "main.py").write_text("def main():\n    pass\n")
        (p1 / "tests").mkdir()
        (p1 / "tests" / "test_main.py").write_text("def test_main():\n    assert 1\n")

        yield str(base)


class TestScanCommand:
    def test_scan_help(self):
        """scan command exists in help."""
        runner = CliRunner()
        result = runner.invoke(cli, ["scan", "--help"])
        assert result.exit_code == 0
        assert "directory" in result.output.lower()

    def test_json_help(self):
        """report-json command exists in help."""
        runner = CliRunner()
        result = runner.invoke(cli, ["report-json", "--help"])
        assert result.exit_code == 0

    def test_scan_basic(self, temp_dir):
        """scan command produces output."""
        runner = CliRunner()
        result = runner.invoke(cli, ["scan", temp_dir])
        assert result.exit_code == 0
        assert "tgd-test-product" in result.output
        assert "Health" in result.output

    def test_scan_nonexistent_dir(self):
        """scan fails with nonexistent directory."""
        runner = CliRunner()
        result = runner.invoke(cli, ["scan", "/nonexistent/path"])
        assert result.exit_code != 0

    def test_scan_verbose_flag(self, temp_dir):
        """scan with --verbose produces output."""
        runner = CliRunner()
        result = runner.invoke(cli, ["scan", temp_dir, "--verbose"])
        assert result.exit_code == 0
        assert "tgd-test-product" in result.output


class TestSummaryCommand:
    def test_summary_basic(self, temp_dir):
        """summary command produces output."""
        runner = CliRunner()
        result = runner.invoke(cli, ["summary", temp_dir])
        assert result.exit_code == 0
        assert "Products" in result.output or "Summary" in result.output


class TestJsonCommand:
    def test_json_basic(self, temp_dir):
        """json command produces valid JSON."""
        runner = CliRunner()
        result = runner.invoke(cli, ["report-json", temp_dir])
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert "products" in data
        assert "summary" in data
        assert len(data["products"]) == 1
        assert data["products"][0]["name"] == "tgd-test-product"

    def test_json_empty_dir(self):
        """json command handles directories with no products."""
        with tempfile.TemporaryDirectory() as tmpdir:
            runner = CliRunner()
            result = runner.invoke(cli, ["report-json", tmpdir])
            assert result.exit_code == 0
            data = json.loads(result.output)
            assert data["summary"]["total_products"] == 0
