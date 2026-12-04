# Synthetic Spatial Modeling — Corridor Intelligence

**Status:** SIMULATION_ONLY · **Authority:** ADVISORY_ONLY · **External effects:** 0

## Purpose
Provide a reproducible schematic network for exploring corridor relationships and testing scenario logic before importing verified geospatial data.

## Data layers
1. **Corridors:** four corridor descriptions and source-provided distance estimates.
2. **Nodes:** named city/waypoint labels positioned in an artificial X/Y schematic.
3. **Edges:** sequential links between schematic nodes, with corridor distance divided evenly across segments.
4. **Scenario layer:** assumed delay and flow-index reduction on selected corridor edges.
5. **Evidence layer:** explicit status labels to prevent synthetic outputs from being mistaken for observed facts.

## Important limits
- X/Y coordinates are schematic and are not latitude/longitude.
- Evenly divided segment distances are modeling conveniences, not measured segment lengths.
- The base flow index of 100 is an arbitrary index, not trucks/hour, tonnage, or measured demand.
- Scenario delays and flow reductions are user-selected assumptions, not forecasts.
- No live maps, telemetry, road closures, grid data, or external APIs are queried.
- Distances and corridor descriptions are **source-provided estimates — verification pending**.

## Run locally
```bash
python -m corridor_intelligence.spatial_model
```

If running from inside the `corridor_intelligence` folder:
```bash
python spatial_model.py
```

## Next validation steps
1. Replace schematic X/Y positions with verified coordinates from an authoritative source.
2. Store source URL, retrieval date, coordinate precision, and verification status per feature.
3. Use GeoJSON or a projected coordinate reference system for map display and spatial operations.
4. Calibrate flow and delay assumptions with sourced observations before estimating economic impact.
5. Add deterministic tests for distance allocation, scenario boundaries, and evidence labels.

**Provenance:** Proposal based on data provided by Jacob Wayne Kinnaird. Verification status remains separate from provenance.
