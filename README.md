# Smart Campus Route Finder

**A Python desktop application demonstrating campus navigation with graph data structures and Dijkstra's shortest-path algorithm.**

> **Academic demo notice:** The buildings, connections, distances, and drawing coordinates included in this project are illustrative sample data. They are not verified Rayat Bahra University measurements or GPS locations. Replace the sample `CAMPUS` and `ROADS` data in `main.py` with verified campus information before using this as a real navigation system.

## Features

- Find the shortest available route with Dijkstra's algorithm.
- Display up to three shortest simple alternative routes.
- Search campus locations by name, type, description, or services.
- View building descriptions and available services.
- Close and reopen roads; closed roads are excluded from route calculations.
- View a schematic campus graph and highlight the selected route.
- Open an OpenStreetMap search for Rayat Bahra University in a web browser.
- English-language Tkinter desktop interface.

## Requirements

- Python 3.10 or later recommended.
- Tkinter (included with most standard Python installations).
- No third-party Python packages are required.

## Run on Windows

1. Download or clone this repository.
2. Extract the project folder if downloaded as a ZIP file.
3. Open Command Prompt in the project folder.
4. Run:

   ```bash
   py main.py
   ```

   If `py` is not available, try:

   ```bash
   python main.py
   ```

## Run the tests

The project includes unit tests for the graph and route algorithms. From the project folder, run:

```bash
python -m unittest discover -s tests -v
```

## How the DSA works

- **Vertices (nodes):** campus locations such as Main Gate, Library, Computer Lab, and Cafeteria.
- **Edges:** roads connecting two locations.
- **Weights:** road distances in meters. All weights must be non-negative.
- **Adjacency list:** `build_graph()` creates the graph representation.
- **Dijkstra's algorithm:** `dijkstra()` uses a min-priority queue to calculate a shortest path.
- **Alternative routes:** `all_simple_routes()` explores simple paths in increasing accumulated distance. This is intended for the small demonstration graph, not very large road networks.

## Demo workflow

1. Select **Main Gate** as the starting point and **Computer Lab** as the destination.
2. Select **Find Shortest Route**.
3. Select **Show Alternative Routes** to compare up to three routes.
4. Select a road in the road list and use **Close / Reopen Selected Road**.
5. Recalculate the route to see how the road closure changes navigation.
6. Search for **Library** and select **Building Details**.

## Project structure

```text
SmartCampusRouteFinder/
├── main.py
├── README.md
├── PROJECT_REPORT.md
├── LICENSE
├── .gitignore
└── tests/
    └── test_routes.py
```

## Important limitations

- This is a graph-algorithm demonstration, not a live GPS navigation application.
- The campus map inside the application is schematic and uses drawing coordinates, not latitude/longitude.
- The OpenStreetMap button opens a browser search; it does not import map roads into the application.
- Route accuracy depends entirely on replacing the sample graph with verified paths and measured distances.
- Alternative-route enumeration is suitable for this small demo graph; larger networks need a more scalable routing approach.

## Customizing the campus data

Edit `CAMPUS` and `ROADS` near the top of `main.py`:

- Add or rename locations in `CAMPUS`.
- Give each location a unique drawing coordinate `(x, y)` between approximately `0..560` and `0..460`.
- Add road connections to `ROADS` as `(location_a, location_b, distance_in_meters)`.
- Ensure every road endpoint exists in `CAMPUS` and every distance is non-negative.
- Use measured or otherwise verified campus information; do not present sample values as real campus data.

## License

This project is provided for educational use under the MIT License. See [LICENSE](LICENSE).
