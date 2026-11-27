import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import itertools
import webbrowser
from urllib.parse import quote_plus

"""
Smart Campus Route Finder
DSA: weighted graph, Dijkstra shortest path, and alternative simple routes.
Campus distances/coordinates are DEMO DATA. Replace with measured campus data.
No third-party Python packages are required.
"""

CAMPUS_NAME = "Rayat Bahra University, Punjab, India"  # Map search label; graph data below is illustrative.
# (x, y) are illustrative drawing coordinates, not GPS coordinates.
CAMPUS = {
    "Main Gate": {"xy": (90, 260), "type": "Entrance", "description": "Main entrance to the campus.", "services": "Entry and exit; visitor directions."},
    "Library": {"xy": (280, 150), "type": "Academic", "description": "Campus library and study area.", "services": "Books, study desks, reading space."},
    "Computer Lab": {"xy": (500, 250), "type": "Academic", "description": "Computer laboratory for practical sessions.", "services": "Computers, practical classes, software access."},
    "Cafeteria": {"xy": (350, 390), "type": "Food", "description": "Food and refreshment area.", "services": "Meals, snacks, drinks."},
}
# Each undirected road is listed once: (location A, location B, distance in meters).
ROADS = [
    ("Main Gate", "Library", 250),
    ("Main Gate", "Cafeteria", 400),
    ("Library", "Computer Lab", 250),
    ("Library", "Cafeteria", 180),
    ("Computer Lab", "Cafeteria", 220),
]
BG = "#0b1220"
PANEL = "#111c30"
PANEL2 = "#17243b"
TEXT = "#edf3ff"
MUTED = "#a8b8d4"
GOLD = "#f5c451"
CYAN = "#50d6d0"
ROUTE = "#ffcf57"
EDGE = "#40516f"
GREEN = "#72e0a4"
RED = "#ff7777"


def edge_key(a, b):
    return frozenset((a, b))


def build_graph(closed_roads=None):
    """Build adjacency dictionary, excluding closed roads."""
    closed_roads = closed_roads or set()
    graph = {name: {} for name in CAMPUS}
    for a, b, distance in ROADS:
        if edge_key(a, b) in closed_roads:
            continue
        graph[a][b] = distance
        graph[b][a] = distance
    return graph


def dijkstra(graph, start, destination):
    """Return (path, distance); return ([], infinity) when unreachable."""
    distances = {node: float("inf") for node in graph}
    previous = {}
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        if node == destination:
            break
        for neighbor, weight in graph[node].items():
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))
    if distances[destination] == float("inf"):
        return [], float("inf")
    path = [destination]
    while path[-1] != start:
        path.append(previous[path[-1]])
    path.reverse()
    return path, distances[destination]


def alternative_routes(graph, start, destination, limit=3):
    """Find up to `limit` shortest simple paths for this small campus graph."""
    counter = itertools.count()
    queue = [(0, next(counter), [start])]
    found = []
    while queue and len(found) < limit:
        distance, _, path = heapq.heappop(queue)
        node = path[-1]
        if node == destination:
            found.append((path, distance))
            continue
        for neighbor, weight in graph[node].items():
            if neighbor not in path:
                heapq.heappush(queue, (distance + weight, next(counter), path + [neighbor]))
    return found


def all_simple_routes(graph, start, destination, limit=3):
    """Enumerate routes by accumulated distance; works well for a small campus graph."""
    counter = itertools.count()
    queue = [(0, next(counter), [start])]
    found = []
    while queue and len(found) < limit:
        distance, _, path = heapq.heappop(queue)
        node = path[-1]
        if node == destination:
            found.append((path, distance))
            continue
        for neighbor, weight in graph[node].items():
            if neighbor not in path:
                heapq.heappush(queue, (distance + weight, next(counter), path + [neighbor]))
    return found


class SmartCampusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Campus Route Finder | Rayat Bahra University")
        self.root.geometry("1220x800")
        self.root.minsize(1000, 680)
        self.root.configure(bg=BG)
        self.closed_roads = set()
        self.current_path = []
        self.alternatives = []
        self.start_var = tk.StringVar(value="Main Gate")
        self.end_var = tk.StringVar(value="Computer Lab")
        self.search_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Choose locations, then calculate a route.")
        self.distance_var = tk.StringVar(value="—")
        self.hops_var = tk.StringVar(value="—")
        self.path_var = tk.StringVar(value="No route calculated yet.")
        self.detail_title = tk.StringVar(value="Select a building")
        self.detail_type = tk.StringVar(value="Building information will appear here.")
        self.detail_services = tk.StringVar(value="")
        self._setup_styles()
        self._build_ui()
        self.search_var.trace_add("write", self._filter_locations)
        self.draw_map()

    def _setup_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Campus.TCombobox", fieldbackground="#eaf0fb", background="#eaf0fb",
                        foreground="#15233a", padding=7, font=("Segoe UI", 10))
        style.map("Campus.TCombobox", fieldbackground=[("readonly", "#eaf0fb")])
        style.configure("Campus.TButton", font=("Segoe UI", 10, "bold"), padding=(10, 8),
                        background=GOLD, foreground="#172033", borderwidth=0)
        style.map("Campus.TButton", background=[("active", "#ffdb7b")])
        style.configure("Secondary.TButton", font=("Segoe UI", 9, "bold"), padding=(9, 7),
                        background=PANEL2, foreground=TEXT, borderwidth=0)
        style.map("Secondary.TButton", background=[("active", "#243653")])

    def _label(self, parent, text, color=MUTED, size=9, bold=True):
        return tk.Label(parent, text=text, bg=PANEL, fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"))

    def _build_ui(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=22, pady=(15, 10))
        tk.Label(header, text="RAYAT BAHRA UNIVERSITY  /  CAMPUS NAVIGATION", bg=BG, fg=GOLD,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(header, text="Route Finder", bg=BG, fg=TEXT,
                 font=("Segoe UI", 24, "bold")).pack(anchor="w")
        tk.Label(header, text="Shortest paths • campus directory • road closures • illustrative demo data",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w")

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=22, pady=(0, 12))
        body.columnconfigure(0, weight=0, minsize=315)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        left = tk.Frame(body, bg=PANEL, highlightbackground="#243653", highlightthickness=1)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        left.configure(width=315)
        left.grid_propagate(False)
        tk.Label(left, text="PLAN YOUR ROUTE", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=18, pady=(16, 8))

        self._label(left, "SEARCH CAMPUS LOCATIONS").pack(anchor="w", padx=18, pady=(8, 4))
        search = ttk.Entry(left, textvariable=self.search_var, font=("Segoe UI", 10))
        search.pack(fill="x", padx=18)
        search.insert(0, "")

        self._label(left, "STARTING POINT").pack(anchor="w", padx=18, pady=(14, 4))
        self.start_box = ttk.Combobox(left, textvariable=self.start_var, values=list(CAMPUS),
                                      state="readonly", style="Campus.TCombobox")
        self.start_box.pack(fill="x", padx=18)
        self._label(left, "DESTINATION").pack(anchor="w", padx=18, pady=(12, 4))
        self.end_box = ttk.Combobox(left, textvariable=self.end_var, values=list(CAMPUS),
                                    state="readonly", style="Campus.TCombobox")
        self.end_box.pack(fill="x", padx=18)

        ttk.Button(left, text="Find Shortest Route", style="Campus.TButton",
                   command=self.find_route).pack(fill="x", padx=18, pady=(16, 6))
        ttk.Button(left, text="Show Alternative Routes", style="Secondary.TButton",
                   command=self.show_alternatives).pack(fill="x", padx=18, pady=3)
        ttk.Button(left, text="Building Details", style="Secondary.TButton",
                   command=self.show_selected_details).pack(fill="x", padx=18, pady=3)
        ttk.Button(left, text="Open Real Map in Browser", style="Secondary.TButton",
                   command=self.open_real_map).pack(fill="x", padx=18, pady=3)

        tk.Frame(left, bg="#2a3a55", height=1).pack(fill="x", padx=18, pady=13)
        tk.Label(left, text="ROUTE SUMMARY", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=18)
        self._label(left, "TOTAL DISTANCE", size=8).pack(anchor="w", padx=18, pady=(9, 1))
        tk.Label(left, textvariable=self.distance_var, bg=PANEL, fg=GOLD,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=18)
        self._label(left, "LOCATIONS IN ROUTE", size=8).pack(anchor="w", padx=18, pady=(7, 1))
        tk.Label(left, textvariable=self.hops_var, bg=PANEL, fg=CYAN,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=18)
        tk.Label(left, text="DSA: Graph + Dijkstra", bg=PANEL, fg=GREEN,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(9, 0))

        right = tk.Frame(body, bg=PANEL, highlightbackground="#243653", highlightthickness=1)
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)
        map_header = tk.Frame(right, bg=PANEL)
        map_header.grid(row=0, column=0, sticky="ew", padx=16, pady=(14, 8))
        tk.Label(map_header, text="CAMPUS MAP", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(side="left")
        tk.Label(map_header, text="● Buildings   ━ Shortest route   × Closed road",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 8)).pack(side="right")
        self.canvas = tk.Canvas(right, bg="#101c2e", highlightthickness=0)
        self.canvas.grid(row=1, column=0, sticky="nsew", padx=14, pady=(0, 10))
        self.canvas.bind("<Configure>", lambda _event: self.draw_map())
        bottom = tk.Frame(right, bg=PANEL2)
        bottom.grid(row=2, column=0, sticky="ew", padx=14, pady=(0, 8))
        tk.Label(bottom, text="RESULT", bg=PANEL2, fg=GOLD,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=12, pady=(8, 2))
        tk.Label(bottom, textvariable=self.path_var, bg=PANEL2, fg=TEXT,
                 font=("Segoe UI", 10), wraplength=760, justify="left").pack(
                     anchor="w", padx=12, pady=(0, 8))
        detail = tk.Frame(right, bg=PANEL)
        detail.grid(row=3, column=0, sticky="ew", padx=14, pady=(0, 10))
        tk.Label(detail, textvariable=self.detail_title, bg=PANEL, fg=CYAN,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(detail, textvariable=self.detail_type, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 9), wraplength=760, justify="left").pack(anchor="w", pady=(2, 0))
        tk.Label(detail, textvariable=self.detail_services, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9), wraplength=760, justify="left").pack(anchor="w", pady=(2, 0))

        controls = tk.Frame(right, bg=PANEL)
        controls.grid(row=4, column=0, sticky="ew", padx=14, pady=(0, 12))
        ttk.Button(controls, text="Close / Reopen Selected Road", style="Secondary.TButton",
                   command=self.toggle_selected_road).pack(side="left", padx=(0, 7))
        ttk.Button(controls, text="Show All Locations", style="Secondary.TButton",
                   command=self.show_all_locations).pack(side="left", padx=7)
        ttk.Button(controls, text="Reset", style="Secondary.TButton",
                   command=self.reset_map).pack(side="left", padx=7)
        self.road_box = ttk.Combobox(controls, values=self._road_labels(), state="readonly", width=31)
        self.road_box.pack(side="right")
        if self._road_labels():
            self.road_box.current(0)

        tk.Label(self.root, textvariable=self.status_var, bg=BG, fg=MUTED,
                 anchor="w", font=("Segoe UI", 9)).pack(fill="x", padx=24, pady=(0, 10))

    def _road_labels(self):
        return [f"{a} ↔ {b} ({d} m)" for a, b, d in ROADS]

    def _filter_locations(self, *_):
        query = self.search_var.get().strip().lower()
        values = [name for name, info in CAMPUS.items()
                  if query in name.lower() or query in info["type"].lower()
                  or query in info["description"].lower() or query in info["services"].lower()]
        self.start_box["values"] = values or list(CAMPUS)
        self.end_box["values"] = values or list(CAMPUS)
        if query and values:
            self.detail_title.set("Search results")
            self.detail_type.set(", ".join(values))
            self.detail_services.set("Choose a result in the Start or Destination list.")
        elif not query:
            self.detail_title.set("Select a building")
            self.detail_type.set("Building information will appear here.")
            self.detail_services.set("")

    def show_selected_details(self):
        name = self.end_var.get()
        info = CAMPUS[name]
        self.detail_title.set(f"{name}  •  {info['type']}")
        self.detail_type.set(info["description"])
        self.detail_services.set("Services: " + info["services"])
        self.status_var.set(f"Showing details for {name}.")

    def open_real_map(self):
        # The campus name must be configured above. This opens a real map search in the browser;
        # route distances in the desktop app still come from the graph data below.
        if not CAMPUS_NAME or CAMPUS_NAME == "YOUR UNIVERSITY CAMPUS":
            messagebox.showinfo(
                "Set your university",
                "Open main.py in Notepad and replace CAMPUS_NAME = 'YOUR UNIVERSITY CAMPUS' "
                "with your university's exact name and city, then run the program again."
            )
            return
        url = "https://www.openstreetmap.org/search?query=" + quote_plus(CAMPUS_NAME)
        webbrowser.open(url)
        self.status_var.set("Opened OpenStreetMap search. Campus graph distances remain sample data until updated.")

    def toggle_selected_road(self):
        label = self.road_box.get()
        if not label:
            messagebox.showinfo("Choose a road", "Select a road from the list first.")
            return
        road_index = self._road_labels().index(label)
        a, b, distance = ROADS[road_index]
        key = edge_key(a, b)
        if key in self.closed_roads:
            self.closed_roads.remove(key)
            action = "reopened"
        else:
            self.closed_roads.add(key)
            action = "closed"
        self.current_path = []
        self.alternatives = []
        self.status_var.set(f"Road {a} ↔ {b} ({distance} m) {action}. Recalculate the route.")
        self.path_var.set(f"Road updated: {a} ↔ {b}. Choose Find Shortest Route.")
        self.distance_var.set("—")
        self.hops_var.set("—")
        self.draw_map()

    def _canvas_positions(self):
        width = max(self.canvas.winfo_width(), 450)
        height = max(self.canvas.winfo_height(), 300)
        margin_x, margin_y = 65, 48
        usable_w, usable_h = max(1, width - 2 * margin_x), max(1, height - 2 * margin_y)
        return {name: (margin_x + info["xy"][0] / 560 * usable_w,
                       margin_y + info["xy"][1] / 460 * usable_h)
                for name, info in CAMPUS.items()}

    def draw_map(self):
        if not hasattr(self, "canvas"):
            return
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 450)
        height = max(self.canvas.winfo_height(), 300)
        for x in range(0, width, 30):
            self.canvas.create_line(x, 0, x, height, fill="#172941")
        for y in range(0, height, 30):
            self.canvas.create_line(0, y, width, y, fill="#172941")
        positions = self._canvas_positions()
        for a, b, distance in ROADS:
            x1, y1 = positions[a]
            x2, y2 = positions[b]
            closed = edge_key(a, b) in self.closed_roads
            color = RED if closed else EDGE
            dash = (6, 4) if closed else None
            self.canvas.create_line(x1, y1, x2, y2, fill=color, width=3, dash=dash)
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.canvas.create_rectangle(mx - 25, my - 10, mx + 25, my + 10,
                                         fill="#101c2e", outline="")
            self.canvas.create_text(mx, my, text=("CLOSED" if closed else f"{distance} m"),
                                    fill=RED if closed else "#9fb2d0", font=("Segoe UI", 8, "bold" if closed else "normal"))
        if len(self.current_path) > 1:
            for a, b in zip(self.current_path, self.current_path[1:]):
                x1, y1 = positions[a]
                x2, y2 = positions[b]
                self.canvas.create_line(x1, y1, x2, y2, fill=ROUTE, width=7, capstyle=tk.ROUND)
                self.canvas.create_line(x1, y1, x2, y2, fill="#fff0b8", width=2)
        for index, (name, info) in enumerate(CAMPUS.items(), start=1):
            x, y = positions[name]
            is_start, is_end = name == self.start_var.get(), name == self.end_var.get()
            fill, outline = "#213b5b", CYAN
            if is_start:
                fill, outline = "#174b46", GREEN
            if is_end:
                fill, outline = "#57451b", GOLD
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=fill, outline=outline, width=3)
            self.canvas.create_text(x, y, text=str(index), fill=TEXT, font=("Segoe UI", 11, "bold"))
            self.canvas.create_text(x, y+32, text=name, fill=TEXT, font=("Segoe UI", 9, "bold"))
        self.canvas.create_text(12, height-12, anchor="sw",
                                text="Illustrative layout • sample distances • red dashed roads are closed",
                                fill="#7f93b3", font=("Segoe UI", 8))

    def find_route(self):
        start, end = self.start_var.get(), self.end_var.get()
        if start == end:
            self.current_path = [start]
            self.distance_var.set("0 meters")
            self.hops_var.set("1 location")
            self.path_var.set(f"You are already at {start}. Choose a different destination.")
            self.status_var.set("Start and destination are the same.")
            self.draw_map()
            self.show_selected_details()
            return
        graph = build_graph(self.closed_roads)
        path, distance = dijkstra(graph, start, end)
        if not path:
            self.current_path = []
            self.distance_var.set("No route")
            self.hops_var.set("—")
            self.path_var.set("No available path. Reopen a road or choose another destination.")
            self.status_var.set("Dijkstra found no route using currently open roads.")
            self.draw_map()
            return
        self.current_path = path
        self.distance_var.set(f"{distance} meters")
        self.hops_var.set(f"{len(path)} locations")
        self.path_var.set("  →  ".join(path))
        self.status_var.set("Shortest available route calculated using Dijkstra's algorithm.")
        self.show_selected_details()
        self.draw_map()

    def show_alternatives(self):
        start, end = self.start_var.get(), self.end_var.get()
        if start == end:
            messagebox.showinfo("Choose locations", "Choose different starting and destination locations.")
            return
        routes = all_simple_routes(build_graph(self.closed_roads), start, end, limit=3)
        self.alternatives = routes
        if not routes:
            messagebox.showwarning("No routes", "No available route. Reopen a road or choose another destination.")
            return
        lines = []
        for i, (path, distance) in enumerate(routes, 1):
            lines.append(f"{i}. {' → '.join(path)}\n   Distance: {distance} m")
        self.path_var.set("\n".join(lines))
        self.current_path = routes[0][0]
        self.distance_var.set(f"{routes[0][1]} meters")
        self.hops_var.set(f"{len(routes[0][0])} locations")
        self.status_var.set(f"Showing {len(routes)} shortest available simple route(s), ordered by distance.")
        self.draw_map()

    def show_all_locations(self):
        self.current_path = []
        self.distance_var.set("—")
        self.hops_var.set("—")
        self.path_var.set("All campus locations and connecting roads are shown.")
        self.status_var.set("Showing all locations. Red dashed roads are currently closed.")
        self.draw_map()

    def reset_map(self):
        self.closed_roads.clear()
        self.start_var.set("Main Gate")
        self.end_var.set("Computer Lab")
        self.search_var.set("")
        self.current_path = []
        self.alternatives = []
        self.distance_var.set("—")
        self.hops_var.set("—")
        self.path_var.set("No route calculated yet.")
        self.status_var.set("Reset complete. All roads are open.")
        self.draw_map()


def main():
    root = tk.Tk()
    SmartCampusApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
