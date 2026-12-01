# Hue Guardian AI

AI-powered **Behavioral Digital Twin** and **Proactive Intruder Deterrence** engine built on top of Signify Philips Hue (CLIP API v2), MotionAware RF sensing, and Hue Secure edge vision.

## Project Structure
- `src/hue_client.py` — Local Philips Hue CLIP API v2 controller (supports `DRY_RUN=true`).
- `src/behavioral_twin.py` — Markov room-transition sequence generator for realistic Away Mode.
- `src/deterrence_engine.py` — Tiered Stage 1–3 threat escalation & pet false-alarm suppression engine.
- `src/main.py` — FastAPI service and standalone CLI simulation.
- `docs/ARCHITECTURE.md` — Mermaid system architecture diagram and detailed use cases.
- `tests/test_deterrence.py` — Automated pytest suite.
- `.github/workflows/ci.yml` — Automated GitHub Actions test pipeline.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# Run standalone simulation
python -m src.main

# Run tests
pytest

# Start FastAPI webhook server
uvicorn src.main:app --reload
```
