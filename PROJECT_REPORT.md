# Project Report: Smart Campus Route Finder

## 1. Introduction

Smart Campus Route Finder is an educational Python desktop application that demonstrates how graph data structures and shortest-path algorithms can support navigation between locations on a campus.

## 2. Objectives

- Represent campus locations and connecting roads as a weighted graph.
- Calculate a shortest route between a selected origin and destination.
- Compare alternative routes.
- Demonstrate how road closures affect route availability.
- Provide a graphical interface for interacting with the demonstration.

## 3. Tools and Technologies

- **Programming language:** Python
- **GUI library:** Tkinter and ttk
- **Data structure:** Weighted adjacency-list graph
- **Algorithm:** Dijkstra's shortest-path algorithm
- **Priority queue:** Python `heapq` module

## 4. System Design

Each campus location is represented as a graph vertex. Each road is an undirected edge with a distance weight measured in meters. The application builds an adjacency-list graph and excludes any road marked as closed.

Dijkstra's algorithm repeatedly processes the unvisited vertex with the smallest known distance. It updates neighboring distances when a shorter route is found and reconstructs the path using predecessor information.

The alternative-route feature enumerates simple paths in increasing total distance. This approach is suitable for the small sample graph included in this academic demonstration.

## 5. Main Modules

- `build_graph()`: creates the adjacency-list graph and applies road closures.
- `dijkstra()`: returns a shortest path and its total distance.
- `all_simple_routes()`: returns up to a requested number of shortest simple paths.
- `SmartCampusApp`: provides the graphical interface, search, route display, building details, and road controls.

## 6. Testing

Automated unit tests cover the shortest route, alternative route ordering, road closure behavior, unreachable destinations, and the start-equals-destination case. Run the tests with:

```bash
python -m unittest discover -s tests -v
```

## 7. Limitations

The included campus locations, road distances, and drawing coordinates are sample data only. They have not been verified against Rayat Bahra University's actual campus layout. The in-app map is schematic, and the OpenStreetMap action only opens a browser search. A real deployment requires verified campus paths, measured distances, and accurate location data.

## 8. Conclusion

The project demonstrates the practical use of weighted graphs, adjacency lists, priority queues, and Dijkstra's algorithm in a campus-routing scenario. It also shows how changes to graph edges, such as closing a road, can change the shortest available route.
