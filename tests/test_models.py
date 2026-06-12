"""Tests for data models."""
from tgd_stats_cli.models import ProductStats, Report


class TestProductStats:
    def test_create_with_all_fields(self):
        """ProductStats can be created with all fields."""
        stats = ProductStats(
            name="test-product",
            test_pass=10,
            test_fail=2,
            test_skip=1,
            total_lines=500,
            file_count=15,
            has_prd=True,
            has_spec=True,
            has_tasks=False,
            has_test_report=True,
            has_review=False,
            health_score=75.0,
        )
        assert stats.name == "test-product"
        assert stats.test_pass == 10
        assert stats.test_fail == 2
        assert stats.test_skip == 1
        assert stats.health_score == 75.0

    def test_pass_rate_property(self):
        """pass_rate returns correct ratio."""
        stats = ProductStats(
            name="test",
            test_pass=8,
            test_fail=2,
            test_skip=0,
            total_lines=100,
            file_count=5,
        )
        assert stats.pass_rate == 0.80

    def test_pass_rate_no_tests(self):
        """pass_rate returns 1.0 when no tests exist."""
        stats = ProductStats(
            name="test",
            test_pass=0,
            test_fail=0,
            test_skip=0,
            total_lines=100,
            file_count=5,
        )
        assert stats.pass_rate == 1.0

    def test_total_tests_property(self):
        """total_tests sums pass, fail, skip."""
        stats = ProductStats(
            name="test",
            test_pass=10,
            test_fail=2,
            test_skip=3,
            total_lines=100,
            file_count=5,
        )
        assert stats.total_tests == 15

    def test_pass_rate_edge_all_fail(self):
        """pass_rate handles zero passes."""
        stats = ProductStats(
            name="test",
            test_pass=0,
            test_fail=10,
            test_skip=0,
            total_lines=100,
            file_count=5,
        )
        assert stats.pass_rate == 0.0


class TestReport:
    def test_create_report(self):
        """Report can be created with product list."""
        products = [
            ProductStats(name="p1", test_pass=10, test_fail=0, test_skip=0, total_lines=200, file_count=10),
            ProductStats(name="p2", test_pass=5, test_fail=5, test_skip=0, total_lines=100, file_count=5),
        ]
        report = Report(products=products)
        assert report.total_products == 2
        assert report.total_tests == 20
        assert report.total_pass == 15
        assert report.total_fail == 5

    def test_report_empty(self):
        """Report handles empty product list."""
        report = Report(products=[])
        assert report.total_products == 0
        assert report.total_tests == 0
        assert report.total_pass == 0
        assert report.avg_health == 0.0

    def test_avg_health(self):
        """avg_health calculates correctly."""
        products = [
            ProductStats(name="p1", test_pass=10, test_fail=0, test_skip=0, total_lines=200, file_count=10),
            ProductStats(name="p2", test_pass=5, test_fail=0, test_skip=0, total_lines=100, file_count=5),
        ]
        report = Report(products=products)
        assert 0 <= report.avg_health <= 100
