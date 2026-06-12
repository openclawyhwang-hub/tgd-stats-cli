"""Scanner: walks tGD product directories and extracts metrics."""

import json
from pathlib import Path

from tgd_stats_cli.models import ProductStats


REQUIRED_ARTIFACTS = ["PRD.md", "SPEC.md", "TASKS.md", "TEST-REPORT.md", "REVIEW.md"]


class Scanner:
    """Scans a directory for tGD products and collects metrics."""

    def scan(self, directory: str | Path) -> list[ProductStats]:
        """Scan directory for tGD products."""
        base = Path(directory)
        if not base.is_dir():
            return []

        products = []
        for entry in sorted(base.iterdir()):
            if entry.is_dir() and self._is_tgd_product(entry):
                stats = self._scan_product(entry)
                products.append(stats)

        return products

    def _is_tgd_product(self, directory: Path) -> bool:
        """Check if a directory is a tGD product by looking for PRD.md or src/."""
        return (directory / "PRD.md").exists() or (directory / "src").is_dir()

    def _scan_product(self, directory: Path) -> ProductStats:
        """Extract all metrics from a single product directory."""
        name = directory.name
        test_pass, test_fail, test_skip = self._read_test_results(directory)
        total_lines, file_count = self._count_source(directory)
        artifacts = self._check_artifacts(directory)
        health_score = self._calculate_health_score(
            test_pass=test_pass,
            test_fail=test_fail,
            total_lines=total_lines,
            has_all_artifacts=all(artifacts.values()),
            directory=directory,
        )

        return ProductStats(
            name=name,
            test_pass=test_pass,
            test_fail=test_fail,
            test_skip=test_skip,
            total_lines=total_lines,
            file_count=file_count,
            has_prd=artifacts["PRD.md"],
            has_spec=artifacts["SPEC.md"],
            has_tasks=artifacts["TASKS.md"],
            has_test_report=artifacts["TEST-REPORT.md"],
            has_review=artifacts["REVIEW.md"],
            health_score=health_score,
        )

    def _read_test_results(self, directory: Path) -> tuple[int, int, int]:
        """Read test results from pytest cache."""
        cache_dir = directory / ".pytest_cache" / "v" / "cache"

        # Try reading nodeids and lastfailed
        nodeids_file = cache_dir / "nodeids"
        lastfailed_file = cache_dir / "lastfailed"

        if not nodeids_file.exists():
            # Try JUnit XML fallback
            xml_path = directory / "pytest.xml"
            if xml_path.exists():
                return self._read_junit_xml(xml_path)
            return 0, 0, 0

        try:
            nodeids_data = json.loads(nodeids_file.read_text())
            total = len(nodeids_data) if isinstance(nodeids_data, list) else 0
        except (json.JSONDecodeError, OSError):
            total = 0

        if not lastfailed_file.exists():
            return total, 0, 0  # Assume all passed

        try:
            lastfailed_data = json.loads(lastfailed_file.read_text())
            failed_count = len(lastfailed_data) if isinstance(lastfailed_data, dict) else 0
        except (json.JSONDecodeError, OSError):
            failed_count = 0

        passed = max(0, total - failed_count)
        return passed, failed_count, 0

    def _read_junit_xml(self, path: Path) -> tuple[int, int, int]:
        """Read test results from JUnit XML."""
        try:
            import xml.etree.ElementTree as ET

            tree = ET.parse(str(path))
            root = tree.getroot()
            testsuite = root.find(".//testsuite")
            if testsuite is not None:
                tests = int(testsuite.get("tests", 0))
                failures = int(testsuite.get("failures", 0))
                errors = int(testsuite.get("errors", 0))
                skipped = int(testsuite.get("skipped", 0))
                passed = tests - failures - errors - skipped
                return max(0, passed), failures + errors, skipped
        except Exception:
            pass
        return 0, 0, 0

    def _count_source(self, directory: Path) -> tuple[int, int]:
        """Count total lines and number of files in the product."""
        total_lines = 0
        file_count = 0
        excluded = {".pytest_cache", "__pycache__", ".git", ".ruff_cache", ".coverage", ".egg-info",
                     "node_modules", ".venv", "venv", "htmlcov"}

        for filepath in directory.rglob("*"):
            if not filepath.is_file():
                continue
            # Skip files in hidden directories (exclude dirs like .git/)
            rel = filepath.relative_to(directory)
            skip = False
            for part in rel.parts:
                if part in excluded or (part.startswith(".") and part not in {".gitignore", ".env.example"}):
                    skip = True
                    break
            if skip:
                continue

            # Skip common non-code files
            if filepath.suffix in {".pyc", ".pyo", ".egg-info"}:
                continue
            if filepath.parent.name == "__pycache__":
                continue

            file_count += 1
            try:
                total_lines += sum(1 for _ in filepath.open("rb"))
            except (OSError, IOError):
                pass

        return total_lines, file_count

    def _check_artifacts(self, directory: Path) -> dict[str, bool]:
        """Check which tGD artifact files exist."""
        return {artifact: (directory / artifact).exists() for artifact in REQUIRED_ARTIFACTS}

    def _calculate_health_score(
        self,
        test_pass: int,
        test_fail: int,
        total_lines: int,
        has_all_artifacts: bool,
        directory: Path,
    ) -> float:
        """Calculate health score (0-100) based on multiple factors.

        Weight distribution:
        - Test pass rate: 30%
        - Documentation compliance: 30%
        - Code health: 40% (has tests/, reasonable structure)
        """
        # Test pass rate (30%)
        total_tests = test_pass + test_fail
        if total_tests > 0:
            pass_rate = test_pass / total_tests
        else:
            pass_rate = 1.0  # No tests isn't penalized if it's a config product

        test_score = pass_rate * 30

        # Documentation compliance (30%)
        doc_score = 30.0 if has_all_artifacts else 15.0
        # Check for individual critical artifacts
        has_any_doc = any(
            (directory / a).exists()
            for a in ["PRD.md", "README.md"]
        )
        if not has_any_doc:
            doc_score = 5.0

        # Code health (40%)
        code_health = 0.0
        has_tests_dir = (directory / "tests").is_dir()
        has_src_dir = (directory / "src").is_dir() or (directory / "tgd_stats_cli").is_dir() or (directory / "tgd_check").is_dir()

        if has_src_dir:
            code_health += 20.0
        if has_tests_dir:
            code_health += 15.0
        if total_lines > 0:
            code_health += min(5.0, total_lines / 100)  # Up to 5 points for substance

        return round(test_score + doc_score + code_health, 1)
