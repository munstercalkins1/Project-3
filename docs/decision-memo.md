# Retail Resilience Committee Memo

**AI announcement:** AI was used for documented risk-text review and development support. The analysis and decision are mine.

**Education, not investment advice.**

## Decision requested

Approve the dashboard for **educational decision support only**, subject to the model limitations and monitoring triggers below. The current prototype favors Walmart over Target in the consumer-spending stress scenario; it does not make a personalized investment recommendation.

## What the system analyzes

The system connects corporate-finance evidence (revenue growth, operating margin, debt, and operating cash flow) to an investment allocation decision between Walmart and Target. Its material shared input is consumer spending: changing the assumption adjusts company scores and the proposed allocation.

## Reuse disclosure

This capstone reuses and adapts the Project 2 portfolio-model workflow for scenario-driven allocation and changed-input validation. The earlier asset-allocation setting is adapted here to a Walmart–Target retail comparison, with cited company financial data, a Purdue AI risk-review guard, and a committee-level recommendation.

## Baseline evidence

See `docs/data-sources.md`. The baseline uses fiscal periods ended January 31, 2026. Walmart reported stronger revenue growth and a lower debt-to-operating-cash-flow ratio; Target reported the higher operating margin. These facts do not by themselves establish a buy recommendation.

## Stress test

When consumer spending falls 10% and inflation remains unchanged, the prototype changes from its base case to 79/100 for Walmart and 63/100 for Target, producing a 70%/30% allocation and a **Revise — defensive allocation only** status. See `docs/locked-changed-input-record.md`.

## Limits and monitoring triggers

- Replace scenario coefficients with evidence-supported sensitivities before final use.
- Revisit the decision if either company's operating margin or operating cash flow declines materially.
- Revisit the relative view if Target's discretionary-sales recovery meaningfully outperforms the stated assumptions.
- Treat the system as decision support, not a price target or investment advice.

## AI disclosure

AI is used only to assist documented risk-text review. The analysis and final decision are the student's. Education, not investment advice.
