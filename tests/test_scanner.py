"""Tests for scanner module."""
import tempfile
from pathlib import Path

import pytest
from tgd_stats_cli.scanner import Scanner


@pytest.fixture
def temp_products():
    """Create a temporary directory with mock tGD product directories."""
    with tempfile.TemporaryDirectory() as tmpdir:
        base = Path(tmpdir)

        # Product 1: complete, has tests
        p1 = base / "tgd-product-a"
        p1.mkdir()
        (p1 / "PRD.md").write_text("# PRD\n")
        (p1 / "SPEC.md").write_text("# SPEC\n")
        (p1 / "TASKS.md").write_text("# Tasks\n")
        (p1 / "TEST-REPORT.md").write_text("# Tests\n")
        (p1 / "REVIEW.md").write_text("# Review\n")
        (p1 / "src").mkdir()
        (p1 / "src" / "main.py").write_text("def main():\n    pass\n")
        (p1 / "src" / "utils.py").write_text("def helper():\n    return 42\n")
        (p1 / "tests").mkdir()
        (p1 / "tests" / "test_main.py").write_text("def test_main():\n    assert 1\n")

        # Product 2: minimal, no tests
        p2 = base / "tgd-product-b"
        p2.mkdir()
        (p2 / "PRD.md").write_text("# PRD\n")

        # Product 3: empty directory (not a product)
        p3 = base / "not-a-product"
        p3.mkdir()
        (p3 / "notes.txt").write_text("random notes\n")

        yield base


@pytest.fixture
def scanner():
    return Scanner()


class TestScannerDetection:
    def test_detect_product_by_prd(self, temp_products, scanner):
        """Scanner detects product by presence of PRD.md."""
        products = scanner.scan(temp_products)
        names = [p.name for p in products]
        assert "tgd-product-a" in names
        assert "tgd-product-b" in names
        assert "not-a-product" not in names

    def test_file_count(self, temp_products, scanner):
        """Scanner counts files correctly."""
        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        # src/main.py, src/utils.py, tests/test_main.py, PRD.md, SPEC.md, TASKS.md, TEST-REPORT.md, REVIEW.md
        assert pa.file_count >= 8

    def test_line_count(self, temp_products, scanner):
        """Scanner counts lines of code correctly."""
        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        # main.py: 2 lines, utils.py: 2 lines, test_main.py: 2 lines, plus docs
        assert pa.total_lines >= 6

    def test_artifact_detection(self, temp_products, scanner):
        """Scanner detects which artifacts exist."""
        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        assert pa.has_prd is True
        assert pa.has_spec is True
        assert pa.has_tasks is True
        assert pa.has_test_report is True
        assert pa.has_review is True

        pb = products["tgd-product-b"]
        assert pb.has_prd is True
        assert pb.has_spec is False

    def test_health_score_calculation(self, temp_products, scanner):
        """Health score is between 0 and 100."""
        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        assert 0 <= pa.health_score <= 100
        pb = products["tgd-product-b"]
        assert 0 <= pb.health_score <= 100
        # Product A (complete) should have higher score than B (minimal)
        assert pa.health_score > pb.health_score


class TestScannerPytestCache:
    def test_read_pytest_cache(self, temp_products, scanner):
        """Scanner reads test results from pytest cache JSON."""
        p1 = temp_products / "tgd-product-a"
        cache_dir = p1 / ".pytest_cache" / "v" / "cache"
        cache_dir.mkdir(parents=True)
        nodeids = cache_dir / "nodeids"
        nodeids.write_text("[\"test_main.py::test_main\"]\n")
        lastfailed = cache_dir / "lastfailed"
        lastfailed.write_text("{}\n")  # empty = all passed

        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        assert pa.test_pass >= 1

    def test_read_pytest_cache_with_failures(self, temp_products, scanner):
        """Scanner detects failures from pytest cache."""
        p1 = temp_products / "tgd-product-a"
        cache_dir = p1 / ".pytest_cache" / "v" / "cache"
        cache_dir.mkdir(parents=True)
        nodeids = cache_dir / "nodeids"
        nodeids.write_text("[\"t1\", \"t2\", \"t3\"]\n")
        lastfailed = cache_dir / "lastfailed"
        lastfailed.write_text("{\"t1\": true, \"t3\": true}\n")

        products = {p.name: p for p in scanner.scan(temp_products)}
        pa = products["tgd-product-a"]
        assert pa.test_pass == 1
        assert pa.test_fail == 2
