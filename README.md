# SpatialLab — Jakarta Utara

A single-page WebGIS for examining recurrent inundation exposure and comparing mobility scenarios in North Jakarta. It is an exploratory spatial decision-support tool, not a live flood map or navigation service.

## Run

Extract this archive, open a terminal inside `SpatialLab/`, and run:

```sh
python -m http.server 8000
```

Open `http://localhost:8000/`. JavaScript modules and JSON assets require HTTP; opening `index.html` directly using `file://` is not supported. No npm packages, API key, database or backend are required. Esri basemaps use internet access; select **Tanpa basemap (offline)** in the layer drawer when tiles are unavailable. OpenLayers is bundled locally.

## Read the map

- **Paparan:** citywide exposure, district ranking by source road length share, and polygon-specific exposure. Click district rows, flood polygons, roads or transit points. Select a service code in the transit inspector to see the associated recorded stops.
- **Akses:** select a speed and duration; click a network origin to compare the reachable line length and nodes under normal and obstruction scenarios.
- **Rute:** select an origin and destination; compare shortest-path distance and travel time, or identify a disconnected scenario.
- Use the right tool rail for layers, measurement, buffers and relative density. CSV and GeoJSON export the active analysis; the district export reflects the selected district.

The frequency selector is a **visual polygon filter only**. Exposure and mobility calculations continue to use the union of all recurrent inundation polygons except when an individual hotspot is explicitly selected. Clearing the result resets the selection. A service code identifies recorded point membership, not a mapped route alignment.

## Data & method

Source: the four layers in the supplied v1.4 archive, `SpatialLab_Flood_Mobility.zip`. The original observation period and source publication metadata were not supplied. There is one actual city boundary, 18 recurrent flood polygons, 17,321 road features and 1,043 transit features. No district polygons or transit-route lines have been fabricated.

Original overlays are calculated in EPSG:32748 (UTM 48S) from full-precision source geometry. The citywide exposure length is 340,487.58 m; the sum of district-level rounded source-feature intersections is 340,487.48 m. Both conventions are preserved. A district is an attribute-based road grouping, not a spatial clip by district boundary. Hotspot metrics use individual original polygon intersections; overlapping hotspots must not be summed to obtain the union.

Canonical road arcs are delta encoded at six decimals. Node IDs and deduplicated undirected edge endpoints are reconstructed in source traversal order; original centimeter weights and obstruction flags are stored by edge index. Display coordinates are rounded to five decimals. The renderer removes only redundant collinear intermediate display vertices that are not shared junctions. No simplified geometry feeds analytical results. Exact metrics are retained; displayed/exported geometry is approximate at the stated precision. Exposure spans store arc index, segment index and fractional endpoints, not copied clipped coordinates; in-browser exposure lines are reconstructed and rounded. Source road overlaps are not removed. Exported displayed geometry must not be used to recompute the original full-precision totals.

Scenario assumptions: all edges intersecting the flood union are removed; edges are bidirectional; constant speed; nearest node snap maximum 300 m; no one-way, turn restrictions, traffic, street-access or real-time closure validation. Reachability measures accessible line length, not service-area polygon area. Relative density uses overlapping radial kernels, not probabilities. A transit feature is a recorded point, not a verified unique physical facility.

## Rebuild and verify

Keep the original v1.4 ZIP separately; it is not bundled in this release to avoid carrying duplicate source payloads. Python dependencies for preprocessing only: `shapely` (2.x), `pyproj` (3.x).

```sh
python -m pip install shapely pyproj
python preprocess.py --source /path/to/SpatialLab_Flood_Mobility.zip
python summarize.py --source /path/to/SpatialLab_Flood_Mobility.zip
```

The preprocessing wrapper runs the original source archive's preprocessing and summarization in a temporary directory, asserts exact regression, then emits the semantic delivery assets. The standalone verifier decodes the delivered topology and checks every graph node, edge weight, endpoint, flag, original exposure length, district summary and exposure reference range. It writes `verification.json` with measured raw/gzip data sizes. The original ZIP is the immutable baseline; do not substitute the new release as input.

## Architecture

```
index.html / style.css  — workspace, responsive layout
app.js                  — map and interaction orchestration
src/data.js             — async fetch, arc decoding, display simplification
src/styles.js           — thematic styles
src/network.worker.js   — network computation off main thread
src/exports.js          — scoped CSV and GeoJSON downloads
data/boundary.geojson   — actual city boundary
data/flood_recurrent.geojson
data/roads.topojson     — canonical road geometry
data/transit.geojson
data/analysis.json      — statistics, IDs and span references
data/network.json       — lazy edge weights and obstruction IDs
```

## Verification status

Python regression passed. Offline browser smoke testing passed before the final zero-length display-span cleanup; a repeat run reached the network test and timed out. A complete final-build browser pass is not claimed. The latter executes the source with an in-memory asset harness and a Blob-backed worker (no local socket). It covered loading/rendering, district selection and CSV, search and transit service selection, flood hotspot inspection, isochrone, routing, buffer, heatmap, drawing distance, layer toggle, visual filter and mobile layout. The environment blocked loopback HTTP navigation; live static-server requests and external Esri tiles could not be verified. Use `python -m http.server` and browser DevTools on a normal machine for the remaining acceptance checks. `tests/offline_smoke.py` reproduces the offline test with Python Playwright and a Chromium installation. The preview images use offline mode.
