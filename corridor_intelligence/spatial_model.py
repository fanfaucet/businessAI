"""Simulation-only spatial model for Corridor Intelligence.

All generated coordinates and flows are illustrative. They are not surveyed geometry,
live telemetry, verified infrastructure capacity, or operational routing instructions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from math import cos, radians
from typing import Iterable


@dataclass(frozen=True)
class SpatialNode:
    node_id: str
    label: str
    corridor_id: str
    x_km: float
    y_km: float
    node_type: str = "synthetic_waypoint"
    evidence_status: str = "SYNTHETIC_ONLY"


@dataclass(frozen=True)
class SpatialEdge:
    source: str
    target: str
    corridor_id: str
    distance_km: float
    base_flow_index: float
    evidence_status: str = "SCENARIO_INPUT"


CORRIDORS = [
    {"id": "po_valley", "name": "Po Valley A4/E64", "distance_km": 402.0,
     "cities": ["Turin", "Milan", "Brescia", "Verona", "Venice"]},
    {"id": "western_alpine", "name": "Western Alpine A32/A43/E70", "distance_km": 315.0,
     "cities": ["Turin", "Fréjus", "Chambéry", "Lyon"]},
    {"id": "central_alpine", "name": "Central Alpine A9/A2/A5/E35", "distance_km": 670.0,
     "cities": ["Milan", "Chiasso", "Gotthard", "Basel", "Frankfurt"]},
    {"id": "eastern_alpine", "name": "Eastern Alpine A22/A13/A12/A8/E45", "distance_km": 444.0,
     "cities": ["Verona", "Brenner", "Innsbruck", "Munich"]},
]


def build_synthetic_network(corridors: Iterable[dict] = CORRIDORS):
    """Create normalized schematic coordinates and segment distances.

    The x/y plane is a schematic kilometer-like layout, not a map projection.
    Segment distances divide each source-provided corridor estimate evenly.
    """
    nodes: list[SpatialNode] = []
    edges: list[SpatialEdge] = []
    for ci, corridor in enumerate(corridors):
        cities = corridor["cities"]
        total = float(corridor["distance_km"])
        # Separate corridor lanes for visualization; x positions are schematic.
        lane_y = ci * 90.0
        for i, city in enumerate(cities):
            node_id = f'{corridor["id"]}_{i}'
            nodes.append(SpatialNode(
                node_id=node_id, label=city, corridor_id=corridor["id"],
                x_km=round(total * i / max(len(cities) - 1, 1), 2),
                y_km=lane_y,
            ))
            if i:
                edges.append(SpatialEdge(
                    source=f'{corridor["id"]}_{i-1}', target=node_id,
                    corridor_id=corridor["id"],
                    distance_km=round(total / (len(cities) - 1), 2),
                    base_flow_index=100.0,
                ))
    return nodes, edges


def simulate_disruption(edges: Iterable[SpatialEdge], affected_corridors: set[str],
                        delay_hours: float = 2.0, flow_reduction_pct: float = 20.0):
    """Apply transparent assumptions; output indices, not actual traffic volumes."""
    if delay_hours < 0:
        raise ValueError("delay_hours must be non-negative")
    if not 0 <= flow_reduction_pct <= 100:
        raise ValueError("flow_reduction_pct must be between 0 and 100")

    results = []
    for edge in edges:
        affected = edge.corridor_id in affected_corridors
        results.append({
            **asdict(edge),
            "scenario_affected": affected,
            "assumed_delay_hours": delay_hours if affected else 0.0,
            "scenario_flow_index": round(
                edge.base_flow_index * (1 - flow_reduction_pct / 100), 2
            ) if affected else edge.base_flow_index,
            "interpretation": "SYNTHETIC_SCENARIO_NOT_OBSERVED",
        })
    return results


def network_summary(nodes: Iterable[SpatialNode], edges: Iterable[SpatialEdge]):
    nodes, edges = list(nodes), list(edges)
    return {
        "status": "SIMULATION_ONLY",
        "coordinate_system": "SCHEMATIC_XY_NOT_GEOGRAPHIC",
        "node_count": len(nodes),
        "edge_count": len(edges),
        "corridor_count": len({e.corridor_id for e in edges}),
        "distance_km_total_source_provided": round(sum(c["distance_km"] for c in CORRIDORS), 2),
        "base_flow_index_note": "Index baseline of 100 per segment; not vehicles/hour or measured demand.",
    }


if __name__ == "__main__":
    nodes, edges = build_synthetic_network()
    print(network_summary(nodes, edges))
    scenario = simulate_disruption(edges, {"eastern_alpine"}, delay_hours=3.0,
                                   flow_reduction_pct=25.0)
    print({"scenario": "eastern_alpine_disruption", "affected_edges":
           sum(row["scenario_affected"] for row in scenario),
           "status": "SIMULATION_ONLY"})
