# Cold-Run Record

**Check date:** December 4, 2026  
**Project:** Retail Resilience Dashboard

## First setup attempt

The initial local command `python -m pip install -r requirements.txt` failed because the `python` command was not available on the local PATH.

## Resolution

Python 3.13 was installed at the user level and added to the user PATH. Flask 3.1.3 was then available from `requirements.txt`.

## Successful run and checks

After the resolution, the application compiled and the local Flask test client verified:

- Base scenario: Walmart 82, Target 70, 65% Walmart / 35% Target, status Approve.
- Consumer-spending stress: Walmart 79, Target 63, 70% Walmart / 30% Target, status Revise.
- Invalid scenario input returns the expected 400 error.
- The AI-risk route creates the guarded manual-protocol prompt and rejects a missing excerpt.
- The local dashboard returned HTTP 200 at `http://127.0.0.1:5000/`.

## Limitation

The system uses a manual Purdue GenAI Studio protocol when no API key is configured. The exact prompt, output, model/version, screenshot evidence, and validation decision are preserved in `docs/validation-and-ai-use.md`.
