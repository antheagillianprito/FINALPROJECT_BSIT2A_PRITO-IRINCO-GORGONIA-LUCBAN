# Municipality Route Finder: Graph Pathfinding Project

A Python console app that finds a route between two places using BFS or DFS.

## Municipality and area

- **Municipality:** Catarman, Northern Samar
- **Area modeled:** The main town center area
- **Assumptions:** The map is simplified. All roads can be used in both directions, and distances are not considered. Connections are assumed from how close places are. Capul Island is outside Catarman and was added with no road to test the "no route" case.

## How to run

You need Python 3. Put all the `.py` files in one folder, then run:

```
python main.py
```

Enter a place by its number or name, then choose 1 (BFS) or 2 (DFS).

## Files

| File | Purpose |
|---|---|
| `graph.py` | Map data and graph builder |
| `bfs.py` | Breadth-first search |
| `dfs.py` | Depth-first search |
| `main.py` | Menu, input and output |

## Graph representation

Each location is a node and each road is an edge. The graph is stored as an adjacency list: a dictionary where each place maps to a list of its neighbors. It has 15 locations, including one with no roads to test the "no route" case.

## Algorithms

**BFS** keeps a queue of routes and checks the oldest one first. It explores routes in order of length, so it finds a route with the fewest roads.

**DFS** keeps a stack of routes and checks the newest one first. It follows one path as far as it can before backing up. It finds a valid route, but not always the shortest.

Both keep a `visited` set so they don't go around in circles.

## Sample output

These use our Catarman map.

BFS:

```
Route found using BFS (3 roads):
Municipal Hall -> Cathedral -> Public Market -> Bus Terminal
```

DFS:

```
Route found using DFS (4 roads):
Municipal Hall -> Cathedral -> Public Market -> Jollibee Jacinto Street -> Bus Terminal
```

No route:

```
No route exists from Municipal Hall to Capul Island.
```

## Testing

| Test | Expected result |
|---|---|
| Municipal Hall to Bus Terminal, BFS | Route with 3 roads |
| Municipal Hall to Bus Terminal, DFS | Valid route (4 roads on our map) |
| Municipal Hall to Capul Island | "No route exists" message |
| Unknown location, such as "Mall" | "Unknown location" message |

We also checked that every pair of consecutive places in each route is connected in `graph.py`.

## Team contributions

| Member | Contributions |
|---|---|
| Anthea Gillian Prito | Led the group and chose Catarman, Northern Samar as the town to model. Reviewed the project requirements, set up the program in VS Code, and corrected the Catarman locations in the map. |
| Mariel Gorgonia | Go through bfs.py and dfs.py, add comments in their own words, trace one route by hand, and improve anything they find. |
| Angel Ann Irinco | Check every place and road in graph.py against a map app, fix wrong ones, and draw a simple map for the README. |
| Shiena Lucban | Test valid routes, unknown places and the no-route case, take screenshots of the output, report bugs and finish the README. |
