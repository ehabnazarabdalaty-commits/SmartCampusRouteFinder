import unittest

import main


class RouteAlgorithmTests(unittest.TestCase):
    def test_dijkstra_returns_shortest_route(self):
        graph = main.build_graph()
        path, distance = main.dijkstra(graph, "Main Gate", "Computer Lab")
        self.assertEqual(path, ["Main Gate", "Library", "Computer Lab"])
        self.assertEqual(distance, 500)

    def test_alternative_routes_are_sorted_by_distance(self):
        graph = main.build_graph()
        routes = main.all_simple_routes(graph, "Main Gate", "Computer Lab", limit=3)
        distances = [distance for _path, distance in routes]
        self.assertEqual(distances, sorted(distances))
        self.assertEqual(distances[:3], [500, 620, 650])

    def test_closed_road_changes_shortest_route(self):
        closed = {main.edge_key("Main Gate", "Library")}
        graph = main.build_graph(closed)
        path, distance = main.dijkstra(graph, "Main Gate", "Computer Lab")
        self.assertEqual(path, ["Main Gate", "Cafeteria", "Computer Lab"])
        self.assertEqual(distance, 620)

    def test_unreachable_destination(self):
        graph = {"A": {}, "B": {}}
        path, distance = main.dijkstra(graph, "A", "B")
        self.assertEqual(path, [])
        self.assertEqual(distance, float("inf"))

    def test_same_start_and_destination(self):
        graph = main.build_graph()
        path, distance = main.dijkstra(graph, "Library", "Library")
        self.assertEqual(path, ["Library"])
        self.assertEqual(distance, 0)

    def test_alternative_routes_function_is_import_safe(self):
        graph = main.build_graph()
        routes = main.alternative_routes(graph, "Main Gate", "Computer Lab", limit=3)
        self.assertEqual([distance for _path, distance in routes], [500, 620, 650])


if __name__ == "__main__":
    unittest.main()
