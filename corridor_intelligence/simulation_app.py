"""Alpine Energy & Freight Intelligence — simulation dashboard.
Proposal based on data provided by Jacob Wayne Kinnaird.
All corridor statistics remain verification pending; all geometry and flows are synthetic.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from spatial_model import CORRIDORS, build_synthetic_network, simulate_disruption, network_summary

st.set_page_config(page_title="Corridor Spatial Simulation", page_icon="🗺️", layout="wide")
st.title("Corridor Intelligence — Synthetic Spatial Simulation")
st.caption("Proposal based on data provided by Jacob Wayne Kinnaird | SIMULATION_ONLY")
st.warning("Schematic X/Y positions and flow indices are synthetic. They are not a geographic map, live telemetry, or measured freight demand.")

nodes, edges = build_synthetic_network()
node_df = pd.DataFrame([n.__dict__ for n in nodes])
edge_df = pd.DataFrame([e.__dict__ for e in edges])
summary = network_summary(nodes, edges)

with st.sidebar:
    st.header("Scenario controls")
    selected = st.multiselect(
        "Corridors affected",
        options=[c["id"] for c in CORRIDORS],
        default=["eastern_alpine"],
        format_func=lambda cid: next(c["name"] for c in CORRIDORS if c["id"] == cid),
    )
    delay = st.slider("Assumed delay (hours)", min_value=0.0, max_value=24.0, value=3.0, step=0.5)
    reduction = st.slider("Assumed flow-index reduction (%)", min_value=0, max_value=100, value=25, step=5)
    st.caption("These controls change a synthetic scenario only.")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Corridors", summary["corridor_count"])
m2.metric("Synthetic nodes", summary["node_count"])
m3.metric("Synthetic links", summary["edge_count"])
m4.metric("Source-provided distance total", f'{summary["distance_km_total_source_provided"]:,.0f} km')

scenario_rows = simulate_disruption(
    edges, set(selected), delay_hours=delay, flow_reduction_pct=float(reduction)
)
scenario_df = pd.DataFrame(scenario_rows)
st.subheader("Schematic spatial network")
st.caption("Axes are arbitrary schematic units. City labels identify intended corridor waypoints; plotted positions do not represent actual locations.")
plot_df = node_df.rename(columns={"x_km": "Schematic X", "y_km": "Schematic Y", "label": "Waypoint"})
st.scatter_chart(plot_df, x="Schematic X", y="Schematic Y", color="corridor_id", size=st.session_state.get("point_size", 100))
st.dataframe(
    node_df[["corridor_id", "label", "x_km", "y_km", "evidence_status"]].rename(
        columns={"corridor_id": "Corridor", "label": "Waypoint", "x_km": "Schematic X", "y_km": "Schematic Y", "evidence_status": "Evidence status"}
    ),
    use_container_width=True, hide_index=True,
)

st.subheader("Disruption scenario")
affected = scenario_df[scenario_df["scenario_affected"]]
s1, s2, s3 = st.columns(3)
s1.metric("Affected synthetic links", len(affected))
s2.metric("Assumed delay per affected link", f"{delay:.1f} h")
s3.metric("Flow index after assumption", f"{100 * (1-reduction/100):.0f}" if selected else "100", "baseline index = 100")
st.dataframe(
    scenario_df[["corridor_id", "source", "target", "distance_km", "scenario_affected", "assumed_delay_hours", "base_flow_index", "scenario_flow_index", "interpretation"]].rename(columns={
        "corridor_id":"Corridor", "source":"From node", "target":"To node", "distance_km":"Allocated segment km",
        "scenario_affected":"Affected?", "assumed_delay_hours":"Assumed delay (h)",
        "base_flow_index":"Baseline flow index", "scenario_flow_index":"Scenario flow index", "interpretation":"Evidence label"
    }),
    use_container_width=True, hide_index=True,
)

st.subheader("Export simulation data")
c1, c2, c3 = st.columns(3)
c1.download_button("Download nodes CSV", node_df.to_csv(index=False).encode(), "synthetic_nodes.csv", "text/csv")
c2.download_button("Download links CSV", edge_df.to_csv(index=False).encode(), "synthetic_edges.csv", "text/csv")
c3.download_button("Download scenario CSV", scenario_df.to_csv(index=False).encode(), "synthetic_disruption_scenario.csv", "text/csv")
st.info("No economic loss is calculated because verified freight volume, delay cost, and baseline operational data are not supplied. The scenario is advisory-only and has no external effects.")
with st.expander("Model assumptions and validation status"):
    st.json(summary)
    st.markdown("- Coordinates: schematic X/Y, not latitude/longitude.")
    st.markdown("- Segment lengths: total supplied distance divided evenly among waypoint links.")
    st.markdown("- Flow index: arbitrary baseline of 100, not vehicles/hour.")
    st.markdown("- Corridor distances: source-provided estimates; verification pending.")
    st.markdown("- Live data, map tiles, route APIs, and telemetry: not connected.")
