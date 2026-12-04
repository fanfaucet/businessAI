"""Geographic baseline for Corridor Intelligence.

Coordinates are approximate representative points for map display, not surveyed
road geometry. Route paths, road distances, junction connectivity, and operational
conditions are NOT verified by this file. Do not use for navigation or operational
routing. GeoJSON ordering is [longitude, latitude] (WGS 84).

SIMULATION_ONLY | OBSERVATION_ONLY | AUTHORITY=ADVISORY_ONLY | ExternalEffect=0
"""
from __future__ import annotations

from math import asin, cos, radians, sin, sqrt

# Coordinates are approximate city/pass/tunnel reference points. Place names and
# representative locations should be checked against a versioned OSM extract or
# authoritative national mapping data before production use.
# Values are (latitude, longitude), degrees WGS84.
WAYPOINTS = {
    "turin": {"label": "Turin city centre", "lat": 45.0703, "lon": 7.6869, "kind": "city_centre_approx"},
    "milan": {"label": "Milan city centre", "lat": 45.4642, "lon": 9.1895, "kind": "city_centre_approx"},
    "brescia": {"label": "Brescia city centre", "lat": 45.5416, "lon": 10.2118, "kind": "city_centre_approx"},
    "verona": {"label": "Verona city centre", "lat": 45.4385, "lon": 10.9938, "kind": "city_centre_approx"},
    "venice": {"label": "Venice city centre", "lat": 45.4408, "lon": 12.3155, "kind": "city_centre_approx"},
    "frejus": {"label": "Fréjus road tunnel, Modane-side reference", "lat": 45.1936, "lon": 6.6742, "kind": "tunnel_reference_approx"},
    "chambery": {"label": "Chambéry city centre", "lat": 45.5646, "lon": 5.9178, "kind": "city_centre_approx"},
    "lyon": {"label": "Lyon city centre", "lat": 45.7640, "lon": 4.8357, "kind": "city_centre_approx"},
    "chiasso": {"label": "Chiasso city centre", "lat": 45.8320, "lon": 9.0310, "kind": "city_centre_approx"},
    "gotthard_north": {"label": "Gotthard road tunnel, north portal near Göschenen", "lat": 46.6670, "lon": 8.5890, "kind": "tunnel_portal_approx"},
    "basel": {"label": "Basel city centre", "lat": 47.5596, "lon": 7.5886, "kind": "city_centre_approx"},
    "frankfurt": {"label": "Frankfurt am Main city centre", "lat": 50.1109, "lon": 8.6821, "kind": "city_centre_approx"},
    "brenner": {"label": "Brenner Pass", "lat": 47.0033, "lon": 11.5075, "kind": "mountain_pass_reference"},
    "innsbruck": {"label": "Innsbruck city centre", "lat": 47.2692, "lon": 11.4041, "kind": "city_centre_approx"},
    "munich": {"label": "Munich city centre", "lat": 48.1372, "lon": 11.5756, "kind": "city_centre_approx"},
}

# Existing corridor waypoint labels mapped to the references above. This makes
# the current four corridors mappable, but does not assert that straight lines
# between these points follow the road network.
CORRIDOR_WAYPOINTS = {
    "po_valley": ["turin", "milan", "brescia", "verona", "venice"],
    "western_alpine": ["turin", "frejus", "chambery", "lyon"],
    "central_alpine": ["milan", "chiasso", "gotthard_north", "basel", "frankfurt"],
    "eastern_alpine": ["verona", "brenner", "innsbruck", "munich"],
}


def haversine_km(a: dict, b: dict) -> float:
    """Great-circle distance between representative points, not road distance."""
    lat1, lon1, lat2, lon2 = map(
        radians, (a["lat"], a["lon"], b["lat"], b["lon"])
    )
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    return round(6371.0088 * 2 * asin(sqrt(h)), 2)


def build_geographic_baseline() -> dict:
    """Return approximate georeferenced nodes and straight-line link estimates."""
    nodes, edges = [], []
    for corridor_id, waypoint_ids in CORRIDOR_WAYPOINTS.items():
        for i, waypoint_id in enumerate(waypoint_ids):
            p = WAYPOINTS[waypoint_id]
            nodes.append({
                "node_id": f"{corridor_id}_{i}",
                "waypoint_id": waypoint_id,
                "label": p["label"],
                "corridor_id": corridor_id,
                "latitude": p["lat"],
                "longitude": p["lon"],
                "coordinate_status": "APPROXIMATE_REFERENCE_POINT",
                "geometry_status": "NOT_ROAD_GEOMETRY",
            })
            if i:
                prev_id = waypoint_ids[i - 1]
                edges.append({
                    "source": f"{corridor_id}_{i-1}",
                    "target": f"{corridor_id}_{i}",
                    "corridor_id": corridor_id,
                    "great_circle_km": haversine_km(WAYPOINTS[prev_id], p),
                    "distance_type": "STRAIGHT_LINE_ESTIMATE_NOT_ROAD_DISTANCE",
                    "geometry_status": "STRAIGHT_LINE_NOT_ROUTABLE",
                })
    return {
        "status": "PARTIAL_GEOGRAPHIC_BASELINE",
        "crs": "WGS84",
        "coordinate_order_for_geojson": "longitude, latitude",
        "nodes": nodes,
        "edges": edges,
        "limits": [
            "Approximate representative city/pass/tunnel points; not survey-grade.",
            "Edges are great-circle distances between reference points, not road distances.",
            "No verified road polylines, turn restrictions, ramp topology, closures, or live traffic.",
            "Corridor total distances supplied earlier remain separate estimates pending validation.",
            "Do not use for navigation, dispatch, or safety-critical decisions.",
        ],
    }


if __name__ == "__main__":
    baseline = build_geographic_baseline()
    print({"status": baseline["status"], "node_count": len(baseline["nodes"]),
           "edge_count": len(baseline["edges"]), "crs": baseline["crs"]})
    for edge in baseline["edges"]:
        print(edge)
