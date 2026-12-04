# Corridor Intelligence — Streamlit Simulation

## Boot locally
From the repository root:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
streamlit run corridor_intelligence/simulation_app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`.

## Simulation contents
- Schematic spatial plot of four transport corridors.
- Synthetic waypoint and edge tables.
- Adjustable disruption assumptions (affected corridors, delay, flow-index reduction).
- CSV downloads for nodes, edges, and scenario output.

## Evidence and safety boundary
**SIMULATION_ONLY · AUTHORITY=ADVISORY_ONLY · ExternalEffect=0.** Coordinates are schematic X/Y, not geographic coordinates. Distances are source-provided estimates awaiting independent verification. The baseline flow index is synthetic, not measured traffic. No live feeds or operational routing are connected.

The OpenAI-enabled analyst, if separately configured in the main app, requires a server-side API key and a model name available to the API account. Do not enter secrets or confidential customer data.
