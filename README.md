# Retail Resilience Dashboard

**AI announcement:** I used Purdue GenAI Studio (gemma4:26b-a4b) for guarded source-text risk review and OpenAI Codex for development support. I made the analysis and decision.

**Education, not investment advice.**

FIN 390 capstone prototype comparing Walmart (WMT) and Target (TGT) under a consumer-spending and inflation scenario. The dashboard is educational decision support, not investment advice.

## Decision and intended user

The intended user is a buy-side investment committee. The system asks whether a committee should approve, revise, defer, or reject a defensive retail allocation, and whether the allocation should favor Walmart, Target, or neither.

## Reuse disclosure

This capstone reuses and adapts the Project 2 portfolio-model workflow for scenario-driven allocation and changed-input validation. It replaces the earlier asset-allocation setting with a Walmart–Target retail comparison, adds cited company financial data, a Purdue AI risk-review guard, and a committee-level recommendation.

## What the system does

1. Displays cited baseline financial data for Walmart and Target.
2. Applies a transparent consumer-spending / inflation stress scenario.
3. Converts the corporate-finance effect into a model score and suggested allocation.
4. Creates a guarded Purdue GenAI Studio prompt for source-text risk review; the output must be validated and documented.

## Run locally

Prerequisite: Python 3.10 or later.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Repository map

- `app.py` — Flask web app and calculation endpoints.
- `dist/index.html` — dashboard interface.
- `docs/data-sources.md` — data, calculations, and primary sources.
- `docs/locked-changed-input-record.md` — pre-run prediction and result.
- `docs/validation-and-ai-use.md` — AI prompt, output, guard, and validation.
- `docs/decision-memo.md` — committee memo.
- `docs/launch-post.md` — required product-story draft.
- `docs/video-scripts.md` — recording outlines for Videos 1–3.
- `docs/transcript-video-*.txt` — scripts to record verbatim or correct after recording.
- `docs/executed-output.md` — visible stress-test output report.
- `docs/manifest.md` — Brightspace submission manifest template.

## Data and limitations

The baseline uses company-reported fiscal periods ended January 31, 2026. The scoring coefficients are explicit classroom assumptions, not statistically estimated relationships or price targets. Update any stale figures before the final recording and cite the source and as-of date.

## AI use

The app supports the course’s manual Purdue GenAI Studio protocol when a live API is not configured: preserve the exact prompt, the pasted AI output, and my validation decision. No keys, passwords, or private data are committed. See `docs/validation-and-ai-use.md`.
