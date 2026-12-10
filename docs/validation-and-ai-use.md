# Validation and AI Use Record

**As-of boundary:** Baseline company data uses fiscal years ended January 31, 2026. The source evidence is dated December 3, 2026 and the Purdue interaction evidence is dated December 6, 2026; see `docs/data-sources.md` for the full source list.

## AI component

**Purpose:** Review a short, cited passage from a Walmart or Target annual report / earnings-call transcript for claims about consumer demand, inventory, costs, or supply-chain risk.

**Access route:** Purdue GenAI Studio (manual protocol).

**Named tool and interaction:** Purdue GenAI Studio chat interface; interaction date: December 6, 2026. **MODEL / VERSION: gemma4:26b-a4b**. Screenshot evidence: `docs/purdue-ai-validation.png`.

**Guard:** The model must quote the supporting source phrase for each claim, identify uncertainty, and must not estimate numbers or give investment advice.

## Required final evidence

1. Paste the cited source excerpt.
2. Paste the exact prompt used in GenAI Studio.
3. Paste the AI output.
4. State whether each material claim was accepted, qualified, corrected, or rejected—and why.
5. Preserve a screenshot or transcript of the interaction.

## Locked changed-input record

The consumer-spending test is recorded in `docs/locked-changed-input-record.md`. The prediction was committed before the scenario result was recorded.

## Current status

### Completed review — Target operating cash flow

**Source:** [Target 2025 Form 10-K, cash-flow statement](https://corporate.target.com/investors/annual/2025-annual-report/10-k-report/10-k-part-ii/item-8-financial-statements-and-supplementary-data)

**Source excerpt:**

> Cash flows provided by operating activities were $6.6 billion in 2025 compared with $7.4 billion in 2024.

**Exact prompt:**

> Analyze only the following excerpt. List up to three claims about consumer demand, inventory, costs, or supply-chain risk. Quote the supporting phrase for each claim. Do not estimate numbers or offer investment advice. Flag uncertainty.
>
> SOURCE EXCERPT:
> Cash flows provided by operating activities were $6.6 billion in 2025 compared with $7.4 billion in 2024.

**Purdue GenAI Studio output:**

> Based on the excerpt provided, no claims can be made regarding consumer demand, inventory, costs, or supply-chain risk. The text contains only a comparison of operating cash flows between 2025 and 2024.

**Validation decision: accepted.** The output is appropriately limited to the evidence supplied. It does not make an unsupported explanation for the decline in operating cash flow, estimate any values, or make an investment recommendation. This review demonstrates the guard working as intended: when the source cannot support a requested risk claim, the system identifies that limitation rather than inventing one.

## Reflection and edge-case checks

**What the AI did well:** The Purdue output stayed within the provided excerpt, identified that no listed risk claim was supportable, and avoided an invented causal explanation or investment recommendation.

**Where the AI was limited:** The model could assess only the short excerpt supplied. It could not determine why operating cash flow changed, whether the change was material to valuation, or whether an allocation should change. Those judgments remained mine and required the cited company data and scenario analysis.

**Edge-case checks:** The local application rejects a missing AI excerpt with a 400 error and rejects nonnumeric scenario inputs with a 400 error. The cold-run record also confirms that the base and -10% spending scenarios returned the documented results. These checks are documented in `docs/cold-run-record.md`.
