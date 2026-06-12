"""Click CLI definitions for tgd-stats."""

import click

from tgd_stats_cli.models import Report
from tgd_stats_cli.scanner import Scanner
from tgd_stats_cli.reporter import Reporter


@click.group()
def cli():
    """tgd-stats-cli: Analyze tGD product directories and report health metrics."""


@cli.command()
@click.argument("directory", type=click.Path(exists=True, file_okay=False))
@click.option("--threshold", "-t", type=int, default=0, help="Minimum health score (0-100)")
@click.option("--min-pass-rate", "-p", type=float, default=0.0, help="Minimum test pass rate (0.0-1.0)")
@click.option("--verbose", "-v", is_flag=True, help="Include detailed per-product breakdown")
def scan(directory, threshold, min_pass_rate, verbose):
    """Scan a tGD products directory and print a health report."""
    scanner = Scanner()
    report = Report(products=scanner.scan(directory))

    output = Reporter.format_terminal(report)
    click.echo(output)

    # Check thresholds
    has_violations = False
    for product in report.products:
        if threshold > 0 and product.health_score < threshold:
            click.echo(f"\n❌ {product.name}: health score {product.health_score} < threshold {threshold}")
            has_violations = True
        if min_pass_rate > 0 and product.test_pass / max(product.test_pass + product.test_fail, 1) < min_pass_rate:
            click.echo(f"\n❌ {product.name}: pass rate below minimum {min_pass_rate}")
            has_violations = True

    if has_violations:
        raise click.exceptions.Exit(1)


@cli.command()
@click.argument("directory", type=click.Path(exists=True, file_okay=False))
def summary(directory):
    """Print aggregate summary across all products."""
    scanner = Scanner()
    report = Report(products=scanner.scan(directory))

    click.echo("📊 tGD Stats — Summary")
    click.echo("━" * 40)
    click.echo(f"  Products:      {report.total_products}")
    click.echo(f"  Total tests:   {report.total_tests}")
    click.echo(f"  Passed:        {report.total_pass}")
    click.echo(f"  Failed:        {report.total_fail}")
    click.echo(f"  Avg health:    {report.avg_health:.1f}/100")


@cli.command()
@click.argument("directory", type=click.Path(exists=True, file_okay=False))
def report_json(directory):
    """Output report as JSON."""
    scanner = Scanner()
    report = Report(products=scanner.scan(directory))

    output = Reporter.format_json(report)
    click.echo(output)


def main():
    cli()
