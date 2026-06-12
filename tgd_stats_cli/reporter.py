"""Reporter: formats scan results for terminal and JSON output."""

import json
from tgd_stats_cli.models import Report


class Reporter:
    """Formats Report data into terminal or JSON output."""

    @staticmethod
    def _health_color(score: float) -> str:
        """Return ANSI color code based on health score."""
        if score >= 80:
            return "\033[32m"  # Green
        elif score >= 50:
            return "\033[33m"  # Yellow
        else:
            return "\033[31m"  # Red

    @staticmethod
    def _health_emoji(score: float) -> str:
        if score >= 80:
            return "✅"
        elif score >= 50:
            return "⚠️"
        else:
            return "❌"

    @classmethod
    def format_terminal(cls, report: Report) -> str:
        """Format report as human-readable terminal output with colors."""
        reset = "\033[0m"
        lines = []

        lines.append("🔍 tGD Stats Report")
        lines.append("━" * 50)
        lines.append("")

        if not report.products:
            lines.append("  No products found.")
            lines.append("")

        for product in report.products:
            color = cls._health_color(product.health_score)
            emoji = cls._health_emoji(product.health_score)
            lines.append(f"  {emoji} {color}{product.name}{reset}")
            lines.append(f"     Health:   {color}{product.health_score}/100{reset}")
            lines.append(f"     Tests:    {product.test_pass} passed, {product.test_fail} failed, {product.test_skip} skipped")
            lines.append(f"     Code:     {product.total_lines} lines in {product.file_count} files")

            # Compliance badges
            badges = []
            if product.has_prd:
                badges.append("PRD ✅")
            else:
                badges.append("PRD ❌")
            if product.has_spec:
                badges.append("SPEC ✅")
            else:
                badges.append("SPEC ❌")
            if product.has_tasks:
                badges.append("TASKS ✅")
            else:
                badges.append("TASKS ❌")
            if product.has_test_report:
                badges.append("TEST-REPORT ✅")
            else:
                badges.append("TEST-REPORT ❌")
            if product.has_review:
                badges.append("REVIEW ✅")
            else:
                badges.append("REVIEW ❌")
            lines.append(f"     Docs:     {' | '.join(badges)}")
            lines.append("")

        # Summary section
        lines.append("━" * 50)
        lines.append("📊 Summary")
        lines.append(f"  Products:    {report.total_products}")
        lines.append(f"  Total tests: {report.total_tests} ({report.total_pass} passed, {report.total_fail} failed)")
        avg_color = cls._health_color(report.avg_health)
        lines.append(f"  Avg health:  {avg_color}{report.avg_health:.1f}/100{reset}")

        return "\n".join(lines)

    @classmethod
    def format_json(cls, report: Report) -> str:
        """Format report as JSON string."""
        data = {
            "products": [
                {
                    "name": p.name,
                    "test_pass": p.test_pass,
                    "test_fail": p.test_fail,
                    "test_skip": p.test_skip,
                    "total_lines": p.total_lines,
                    "file_count": p.file_count,
                    "has_prd": p.has_prd,
                    "has_spec": p.has_spec,
                    "has_tasks": p.has_tasks,
                    "has_test_report": p.has_test_report,
                    "has_review": p.has_review,
                    "health_score": p.health_score,
                }
                for p in report.products
            ],
            "summary": {
                "total_products": report.total_products,
                "total_tests": report.total_tests,
                "total_pass": report.total_pass,
                "total_fail": report.total_fail,
                "avg_health": round(report.avg_health, 1),
            },
        }
        return json.dumps(data, indent=2, ensure_ascii=False)
