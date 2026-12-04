# Geographic accuracy status

**Status: PARTIAL GEOGRAPHIC BASELINE — NOT A ROUTABLE ROAD NETWORK**

Proposal based on data provided by Jacob Wayne Kinnaird. Independent validation remains pending.

## What was added

`geographic_baseline.py` records approximate WGS 84 latitude/longitude reference points for the named cities and selected Alpine features, plus great-circle distances between consecutive reference points. It is separate from `spatial_model.py`; the current Streamlit simulation does not yet consume this geographic baseline.

## Evidence and provenance

- GeoJSON coordinate convention: RFC 7946 specifies WGS 84 geographic coordinates and longitude/latitude ordering. https://www.rfc-editor.org/rfc/rfc7946
- Fréjus reference: a Météo-France station record identifies the Tunnel du Fréjus locality near Modane and lists a location of 45°11'37" N, 6°40'27" E. The code's point is a rounded representative reference, not a verified road-centerline point. https://donneespubliques.meteofrance.fr/metadonnees_publiques/fiches/fiche_73157004.pdf
- Brenner Pass reference: GeoNames lists coordinates 47.00528, 11.50836; the code uses a rounded approximate point. https://www.geonames.org/2781423
- Milan and other city reference points are approximate city-centre coordinates and have not all been independently cross-checked in this commit. Example published Italy coordinates include Milan, Turin, Verona and Brescia: https://www.geodatos.net/en/coordinates/italy
- OpenStreetMap/Nominatim can be used as a deliberate, cached validation source, but its public service has strict rate limits and attribution/licensing requirements. Do not implement bulk or repeated public geocoding without following its policy: https://operations.osmfoundation.org/policies/nominatim/ and https://nominatim.org/release-docs/latest/api/Search/

## What the numbers mean

- `latitude` and `longitude`: approximate reference points for visualization.
- `great_circle_km`: spherical great-circle distance between the two points. This is **not** the road distance, tunnel length, travel time, or navigable route length.
- Existing corridor distance figures (402, 315, 670, and 444 km) remain source-provided estimates with independent verification pending. They are not derived from these point-to-point distances.
- A line drawn between waypoint points is not the actual road geometry. The current named waypoints are not necessarily junctions, motorway interchanges, or route endpoints.

## Requirements before claiming geographic accuracy

1. Download a dated OpenStreetMap regional extract or use a licensed authoritative national road dataset; record dataset date, licence, attribution, and file checksum.
2. Replace city-centre proxies with explicit road-network nodes, motorway junctions, and the correct tunnel portals/pass crossings.
3. Store road polylines as GeoJSON LineStrings in WGS 84, with source IDs and tags retained. GeoJSON positions use `[longitude, latitude]` order.
4. Build a routable graph from road segments; validate motorway identifiers, access restrictions, directionality, junction connectivity, and cross-border continuity.
5. Calculate road distance along the polyline/network, not as equal divisions of a corridor total or as great-circle distance.
6. Compare computed route lengths against a reproducible routing engine and at least one independent source; document the tolerance and any alternate route assumptions.
7. Add automated checks for coordinate ranges, duplicate/missing nodes, disconnected edges, route ordering, and distance anomalies.
8. Only after these checks pass should the Streamlit UI label the layer as a road-network map. Until then label it `APPROXIMATE_REFERENCE_POINTS` / `NOT_ROAD_GEOMETRY`.

## Safety and claims boundary

`SIMULATION_ONLY | OBSERVATION_ONLY | AUTHORITY=ADVISORY_ONLY | ExternalEffect=0 | HUMAN_CHOICE=PRIMARY`

This commit does not establish real-time feeds, physical infrastructure status, operational access, independently verified route geometry, or an external partnership. It is not suitable for navigation, dispatch, or safety-critical decisions.
