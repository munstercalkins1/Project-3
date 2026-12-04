"""Retail Resilience Dashboard — FIN 390 capstone prototype.

Run locally:
    python -m pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000.
"""

import os
import math
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

APP_ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder="dist", static_url_path="")


def scenario_result(spending_change: float, inflation_shock: float) -> dict:
    """Apply documented classroom scenario coefficients to the baseline scores."""
    # JavaScript's Math.round (used by the deployed dashboard) rounds .5 upward.
    # Match it here so local Python output and the published browser output agree.
    round_for_display = lambda value: math.floor(value + 0.5)
    walmart_score = round_for_display(max(42, min(92, 82 + spending_change * 0.35 - inflation_shock * 0.42)))
    target_score = round_for_display(max(34, min(88, 70 + spending_change * 0.75 - inflation_shock * 0.62)))
    walmart_weight = round_for_display(max(25, min(85, 50 + (walmart_score - target_score) * 1.25)))
    target_weight = 100 - walmart_weight
    stressed = spending_change <= -10 or inflation_shock >= 10

    return {
        "walmart_score": walmart_score,
        "target_score": target_score,
        "walmart_weight": walmart_weight,
        "target_weight": target_weight,
        "status": "Revise" if stressed else "Approve",
        "decision": (
            "Revise — defensive allocation only"
            if stressed
            else f"Approve — {walmart_weight}% Walmart / {target_weight}% Target"
        ),
        "explanation": (
            "Under this stress case, Walmart receives the larger allocation. Reconsider the decision if projected margins or cash flow fall below the stated monitoring floor."
            if stressed
            else "The current classroom model supports a Walmart overweight. This is decision support, not investment advice."
        ),
    }


def guarded_prompt(excerpt: str) -> str:
    return (
        "Analyze only the following excerpt. List up to three claims about consumer demand, "
        "inventory, costs, or supply-chain risk. Quote the supporting phrase for each claim. "
        "Do not estimate numbers or offer investment advice. Flag uncertainty.\n\n"
        f"SOURCE EXCERPT:\n{excerpt}"
    )


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.post("/api/scenario")
def scenario():
    data = request.get_json(silent=True) or {}
    try:
        spending = float(data.get("spending_change", 0))
        inflation = float(data.get("inflation_shock", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Scenario inputs must be numbers."}), 400
    return jsonify(scenario_result(spending, inflation))


@app.post("/api/ai-risk")
def ai_risk():
    """Provide the validated manual-protocol prompt when no Purdue API key is configured.

    The capstone permits this protocol if the Purdue GenAI Studio API is unavailable:
    preserve the exact prompt, pasted output, and validation decision in the AI-use record.
    """
    data = request.get_json(silent=True) or {}
    excerpt = str(data.get("excerpt", "")).strip()
    if not excerpt:
        return jsonify({"error": "Provide a source excerpt first."}), 400

    # Credentials are intentionally never stored in the repository. The working
    # capstone evidence uses the documented manual Purdue GenAI Studio protocol.
    api_configured = bool(os.getenv("PURDUE_GENAI_API_KEY"))
    return jsonify(
        {
            "mode": "api-configured" if api_configured else "manual-protocol",
            "prompt": guarded_prompt(excerpt),
            "message": (
                "Use the configured Purdue GenAI Studio integration."
                if api_configured
                else "Copy this prompt into Purdue GenAI Studio, then preserve its output and your validation decision in docs/validation-and-ai-use.md."
            ),
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
