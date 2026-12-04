# Locked Changed-Input Record

## Before the run

- **Timestamp:** 2026-12-03T10:37:25-05:00
- **Immutable pre-run commit:** `edc4fc69ad78e1c2acb99d9f9270dfd911a6c493` — `Record pre-run spending scenario prediction`
- **Material input:** Consumer spending change
- **Old value:** 0%
- **New value:** -10%
- **Prediction (student-authored):**

> Ithink that if consumers are spedning less, Walmartand Targets profits/sales can fall, which can lower their values. Between the both of them, Target might be more affected as it relies more on nonessential goods.

- **Expected output direction:** Both company scores and estimated values decrease; Target decreases more than Walmart.
- **Expected decision effect:** Walmart receives a higher recommended allocation than Target, or the system recommends not investing under a severe downturn.

## After the run

- **Result commit:** `8e7c032a86cd94ad3f2399103971a63cd9a9d727` at 2026-12-03T10:38:25-05:00 — `Record consumer spending scenario result`
- **Dashboard inputs:** Consumer spending change = -10%; inflation shock = 0%.
- **Observed outputs:** Walmart score = 79/100; Target score = 63/100; recommended allocation = 70% Walmart / 30% Target.
- **Observed decision effect:** **Revise — defensive allocation only.** The dashboard keeps the larger allocation in Walmart and requires the committee to reconsider approval if projected margins or cash flow fall below the stated floor.
- **Prediction reconciliation:** The result supports the predicted direction: both scores fell from the base case, and Target fell more than Walmart.
- **Failure diagnosis / limitation:** These are prototype outputs driven by illustrative inputs and a transparent scoring rule. Replace the baseline metrics and scenario sensitivities with cited, as-of-date evidence before using this result in the final decision memo.
