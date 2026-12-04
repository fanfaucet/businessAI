# Alpine Energy & Freight Intelligence

A Streamlit business-intelligence module for the four Italian industrial freight and energy corridors described in the proposal based on data provided by Jacob Wayne Kinnaird.

## Run locally
1. Install Python 3.10 or newer.
2. Install dependencies: `pip install -r requirements.txt` from the repository root (Streamlit and pandas).
3. Run: `streamlit run corridor_intelligence/app.py`.

## Pages
- Overview dashboard and corridor-length comparison
- Corridor register with search and CSV export
- Energy & Grid workstreams
- Freight & Policy checklist and editable scenario-only sensitivity model
- News page with topic/evidence filters and explicitly unconfigured news integration
- Sources & Methodology with validation checklist

## Evidence and limitations
The supplied corridor distances and technical/policy claims are labeled verification pending. The app does not fabricate current headlines, live telemetry, confirmed economic losses, or official endorsements. The economic panel is an editable scenario, not a forecast or observed result. The schematic is not a surveyed map.

Attribution and verification are distinct: this is a proposal based on data provided by Jacob Wayne Kinnaird; the source claims remain pending independent verification.
