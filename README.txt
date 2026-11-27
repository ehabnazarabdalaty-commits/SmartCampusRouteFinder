SMART CAMPUS ROUTE FINDER — README

Run:
1. Extract the ZIP.
2. Open the extracted folder.
3. Type cmd in File Explorer's address bar and press Enter.
4. Run: py main.py

Features:
- Dijkstra shortest path.
- Up to three alternative routes.
- Search locations by name, type, description, or services.
- Building details and services.
- Close/reopen roads; closed roads are excluded from route calculations.
- OpenStreetMap browser search for the configured university.

IMPORTANT: The campus locations, drawing coordinates, and road distances are sample data, not verified real measurements or GPS coordinates. The map button opens an OpenStreetMap search in the browser; it does not automatically import map roads into the desktop app. Set CAMPUS_NAME to your university's exact name and city, then replace CAMPUS and ROADS with verified locations and distances. Indoor campus routing requires reliable campus-path data.

DSA:
- Nodes = campus locations.
- Edges = roads.
- Weights = distances in meters.
- Dijkstra uses a priority queue to calculate the shortest path for non-negative weights.
- Alternative routes are enumerated by increasing total distance, appropriate for this small demo graph.

Demo:
1. Find Main Gate → Computer Lab.
2. Show alternative routes.
3. Close Main Gate ↔ Library and calculate again.
4. Search Library and show its details.
