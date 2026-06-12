"""Data models for tGD product stats."""

from dataclasses import dataclass, field


@dataclass
class ProductStats:
    """Statistics for a single tGD product."""

    name: str
    test_pass: int = 0
    test_fail: int = 0
    test_skip: int = 0
    total_lines: int = 0
    file_count: int = 0
    has_prd: bool = False
    has_spec: bool = False
    has_tasks: bool = False
    has_test_report: bool = False
    has_review: bool = False
    health_score: float = 0.0

    @property
    def total_tests(self) -> int:
        return self.test_pass + self.test_fail + self.test_skip

    @property
    def pass_rate(self) -> float:
        total = self.total_tests
        if total == 0:
            return 1.0
        return self.test_pass / total


@dataclass
class Report:
    """Aggregated report for all products in a scan."""

    products: list[ProductStats] = field(default_factory=list)

    @property
    def total_products(self) -> int:
        return len(self.products)

    @property
    def total_tests(self) -> int:
        return sum(p.total_tests for p in self.products)

    @property
    def total_pass(self) -> int:
        return sum(p.test_pass for p in self.products)

    @property
    def total_fail(self) -> int:
        return sum(p.test_fail for p in self.products)

    @property
    def avg_health(self) -> float:
        if not self.products:
            return 0.0
        return sum(p.health_score for p in self.products) / len(self.products)
