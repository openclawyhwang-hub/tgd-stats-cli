# PRD: tgd-stats-cli

## Executive Summary
A CLI tool that analyzes tGD product directories and reports comprehensive health metrics — test pass rates, code size, file counts, artifact compliance, and an overall health score — giving product teams instant visibility into the state of their tGD ecosystem.

## Problem Statement
As the tGD product ecosystem grows (dozens of repos, each with many files), it becomes hard to answer simple questions: "Which products have passing tests? Is our codebase growing or shrinking? Are all products compliant with tGD documentation requirements?" Teams need a single command to get an instant, aggregated health report across all tGD products.

## Target Audience
- tGD product developers tracking their ecosystem health
- CI/CD pipelines that gate on minimum health scores
- Engineering managers needing visibility into product quality
- AI coding agents auditing product state before shipping

## Key Features
1. **`tgd-stats scan <directory>`** — Scan a tGD products directory and print a health report
2. **`tgd-stats summary`** — Aggregate stats across all products (total tests, pass rate, avg health)
3. **`tgd-stats json <directory>`** — Output scan results as JSON for programmatic consumption
4. Per-product metrics: test pass/fail/skip counts, total lines of code, file counts
5. Artifact compliance check: whether PRD.md, SPEC.md, TASKS.md, TEST-REPORT.md exist
6. Health score calculation (0-100) based on test pass rate, documentation completeness, code quality indicators
7. Colorized terminal output with emoji indicators
8. Support for `--threshold` flag to fail if health score below a given value (CI-friendly)

## Success Criteria
- `tgd-stats scan .` produces a readable, colorized report
- `tgd-stats json .` produces valid JSON
- Health score is calculated and meaningful
- Test pass rate is correctly computed from pytest cache/JUnit XML
- Compliance detection correctly identifies missing artifacts
- All tests pass with > 85% coverage
- The tool is pip-installable

## Out of Scope
- Modifying product files (read-only analysis)
- Running tests (only reads existing results)
- Web dashboard
- Historical trend tracking across commits
- Remote repository scanning (local only)

---

## Sign-off
- [ ] **PM**: TBD
- [ ] **DEV**: TBD
- [ ] **QA**: TBD
