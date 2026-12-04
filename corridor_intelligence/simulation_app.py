"""Alpine Energy & Freight Intelligence — simulation dashboard.
Proposal based on data provided by Jacob Wayne Kinnaird.
All corridor statistics remain verification pending; geographic points are approximate.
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
from geographic_baseline import build_geographic_baseline

st.set_page_config(page_title="Corridor Spatial Simulation", page_icon="🗺️", layout="wide")
st.title("Corridor Intelligence — Spatial Simulation")
st.caption("Proposal based on data provided by Jacob Wayne Kinnaird | SIMULATION_ONLY")
st.warning("The geographic layer uses approximate city/pass/tunnel reference points, not road polylines. Straight-line distances are not road distances. Corridor totals and traffic assumptions remain unverified.")

nodes, edges = build_synthetic_network()
node_df = pd.DataFrame([n.__dict__ for n in nodes])
edge_df = pd.DataFrame([e.__dict__ for e in edges])
summary = network_summary(nodes, edges)
geo = build_geographic_baseline()
geo_node_df = pd.DataFrame(geo["nodes"])
geo_edge_df = pd.DataFrame(geo["edges"])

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

st.subheader("Approximate geographic reference points")
st.caption("Points are approximate WGS 84 reference locations for cities, the Fréjus tunnel area, the Gotthard north portal area, and Brenner Pass. This is a point map only: it does not display verified road geometry or a routable network.")
map_df = geo_node_df.rename(columns={"latitude": "lat", "longitude": "lon"})[["lat", "lon", "label", "corridor_id", "coordinate_status"]]
st.map(map_df, latitude="lat", longitude="lon")
st.dataframe(
    geo_node_df[["corridor_id", "label", "latitude", "longitude", "coordinate_status", "geometry_status"]].rename(columns={
        "corridor_id": "Corridor", "label": "Reference point", "latitude": "Latitude", "longitude": "Longitude",
        "coordinate_status": "Coordinate status", "geometry_status": "Geometry status"
    }), use_container_width=True, hide_index=True,
)
st.caption("GeoJSON convention: [longitude, latitude] in WGS 84. See RFC 7946: https://www.rfc-editor.org/rfc/rfc7946")

st.subheader("Resource overlay — planning proxies")
st.caption("SIMULATION_ONLY. These markers classify approximate corridor reference points for planning. They do not assert that a power plant, substation, warehouse, port, or other specific asset exists at the marker.")
resource_layers = {
    "Energy & grid review": ["milan", "brescia", "verona", "lyon", "basel", "munich"],
    "Freight & logistics review": ["turin", "milan", "brescia", "verona", "venice", "lyon", "basel", "frankfurt", "munich"],
    "Alpine crossing review": ["frejus", "gotthard_north", "brenner"],
    "Urban demand review": ["turin", "milan", "brescia", "verona", "venice", "chambery", "lyon", "chiasso", "basel", "frankfurt", "innsbruck", "munich"],
}
resource_selected = st.multiselect(
    "Resource layers to display",
    options=list(resource_layers),
    default=["Energy & grid review", "Freight & logistics review", "Alpine crossing review"],
)
resource_rows = []
for layer in resource_selected:
    for waypoint_id in resource_layers[layer]:
        point = geo_node_df[geo_node_df["waypoint_id"] == waypoint_id]
        if point.empty:
            continue
        p = point.iloc[0]
        resource_rows.append({
            "Resource layer": layer,
            "Reference point": p["label"],
            "lat": p["latitude"],
            "lon": p["longitude"],
            "Status": "PLANNING_PROXY_NOT_VERIFIED_ASSET",
            "Source basis": "Approximate geographic reference point",
        })
resource_df = pd.DataFrame(resource_rows)
if not resource_df.empty:
    st.map(resource_df, latitude="lat", longitude="lon", color="Resource layer")
    st.dataframe(resource_df.drop(columns=["lat", "lon"]), use_container_width=True, hide_index=True)
    st.download_button(
        "Download resource overlay CSV",
        resource_df.to_csv(index=False).encode("utf-8"),
        "resource_overlay_planning_proxies.csv",
        "text/csv",
    )
else:
    st.info("Select at least one resource layer to display its planning proxies.")
st.warning("This overlay identifies where to investigate resources; it does not verify asset existence, ownership, capacity, operating status, or connectivity.")

with st.expander("Point-to-point great-circle distances (not road distances)"):
    st.dataframe(geo_edge_df[["corridor_id", "source", "target", "great_circle_km", "distance_type", "geometry_status"]], use_container_width=True, hide_index=True)
    st.download_button("Download approximate geographic points CSV", geo_node_df.to_csv(index=False).encode(), "approximate_geographic_points.csv", "text/csv")
    st.download_button("Download great-circle link estimates CSV", geo_edge_df.to_csv(index=False).encode(), "great_circle_link_estimates.csv", "text/csv")

st.subheader("Synthetic schematic network")
st.caption("This separate view preserves the original schematic model. Its axes do not represent geographic positions.")
plot_df = node_df.rename(columns={"x_km": "Schematic X", "y_km": "Schematic Y", "label": "Waypoint"})
st.scatter_chart(plot_df, x="Schematic X", y="Schematic Y", color="corridor_id")
st.dataframe(
    node_df[["corridor_id", "label", "x_km", "y_km", "evidence_status"]].rename(columns={
        "corridor_id": "Corridor", "label": "Waypoint", "x_km": "Schematic X", "y_km": "Schematic Y", "evidence_status": "Evidence status"
    }), use_container_width=True, hide_index=True,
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
    }), use_container_width=True, hide_index=True,
)

st.subheader("Export simulation data")
c1, c2, c3 = st.columns(3)
c1.download_button("Download nodes CSV", node_df.to_csv(index=False).encode(), "synthetic_nodes.csv", "text/csv")
c2.download_button("Download links CSV", edge_df.to_csv(index=False).encode(), "synthetic_edges.csv", "text/csv")
c3.download_button("Download scenario CSV", scenario_df.to_csv(index=False).encode(), "synthetic_disruption_scenario.csv", "text/csv")
st.info("No economic loss is calculated because verified freight volume, delay cost, and baseline operational data are not supplied. The scenario is advisory-only and has no external effects.")
with st.expander("Model assumptions and validation status"):
    st.json(summary)
    st.markdown("- Geographic points: approximate WGS 84 reference locations; not all coordinates have independent cross-checks.")
    st.markdown("- Geographic links: great-circle estimates between points, not actual roads or road distances.")
    st.markdown("- Schematic segment lengths: total supplied distance divided evenly among waypoint links.")
    st.markdown("- Flow index: arbitrary baseline of 100, not vehicles/hour.")
    st.markdown("- Corridor distances: source-provided estimates; verification pending.")
    st.markdown("- Live data, verified road polylines, routing APIs, and telemetry: not connected.")
    st.markdown("- Full validation plan: [GEOGRAPHIC_ACCURACY.md](https://github.com/fanfaucet/businessAI/blob/main/corridor_intelligence/GEOGRAPHIC_ACCURACY.md)")
