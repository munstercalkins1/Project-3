# Video Recording Guides

Keep a small webcam view on screen. Open with the required AI disclosure: “I used Purdue GenAI Studio for guarded source-text risk review and OpenAI Codex for development support. I made the analysis and decision. This is education, not investment advice.”

## Video 1 — Research evolution and AI-output check (maximum 6 minutes)

1. State the decision question: what happens to a Walmart/Target allocation if consumer spending weakens?
2. Explain the original expectation recorded before the run: both companies would be affected, with Target potentially more affected because of discretionary exposure.
3. Show `docs/locked-changed-input-record.md` and the Git history / timestamp.
4. Show the Target source excerpt, exact Purdue GenAI Studio prompt, and output in `docs/validation-and-ai-use.md`.
5. Explain the check: the model said the cash-flow excerpt did not support demand, inventory, cost, or supply-chain claims. Accepting that limitation was the correct decision because the source did not establish a cause.
6. Conclude with what changed or was confirmed: the scenario output supported the expected direction, but the model remains a transparent prototype with stated limitations.

## Video 2 — Codebase walkthrough (maximum 10 minutes)

1. Open the repository README and run `python app.py` from a clean terminal.
2. Open the dashboard at `http://127.0.0.1:5000`.
3. Explain the repository map: `app.py`, `dist/index.html`, and the `docs/` evidence files.
4. In `app.py`, explain `scenario_result`: consumer spending and inflation change the company scores; the score difference changes the allocation.
5. In the browser, change spending from 0% to -10% and show the result.
6. Explain the changed-input test and show the corresponding record.
7. Open `docs/data-sources.md` and show the source links and calculations.
8. Explain the AI guard: `guarded_prompt` asks only for evidence-supported risk claims and forbids invented estimates or investment advice.
9. State a limitation: the coefficients are classroom assumptions, not an estimated causal forecasting model.

## Video 3 — Investment-committee presentation (maximum 8 minutes)

1. **Open with the system running live.** Set consumer spending to -10% and show the output.
2. Lead with the decision: “Revise—defensive allocation only. The prototype favors Walmart over Target in the stress case, but does not recommend a blind purchase.”
3. Summarize the evidence: revenue growth, operating margin, operating cash flow, and debt-to-cash-flow.
4. Explain the 70% Walmart / 30% Target stress output and why the shared input causes it.
5. Explain what the system cannot establish: a price target, certainty about future spending, or a causal forecast from a single scenario.
6. Give monitoring triggers: material deterioration in Walmart cash flow or margins, or a stronger-than-assumed Target discretionary-sales recovery.
7. End with the committee ask: approve the system for educational decision support after reviewing the stated inputs and limitations; revise it if the monitoring triggers occur.
