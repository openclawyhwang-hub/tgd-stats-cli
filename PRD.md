# PRD: tgd-stats-cli

## Executive Summary
A CLI tool that reads tGD Factory product data and reports key statistics — completed products, time tracking, and project status.

## Problem Statement
The tGD Product Factory runs hourly, producing new products. There's no quick way to see:
- How many products have been completed?
- What's the average build time?
- Which products are still pending?
- When was each product built?

## Target Audience
- tGD Factory operators (Elon Wang)
- Anyone running the tGD product factory pipeline

## Key Features
1. `tgd-stats list` — List all products (completed + pending)
2. `tgd-stats status` — Show overall factory statistics (totals, completion rate)
3. `tgd-stats timeline` — Show build timeline for completed products
4. `tgd-stats json` — Output raw stats as JSON (for piping to other tools)

## Success Criteria
- [ ] Can read products.json and display product list
- [ ] Can compute and display completion stats
- [ ] Can show timeline of completed builds
- [ ] JSON output is valid JSON
- [ ] All tests pass

## Out of Scope
- Web dashboard / GUI
- Real-time monitoring
- Historical data beyond products.json
- Integration with external services
