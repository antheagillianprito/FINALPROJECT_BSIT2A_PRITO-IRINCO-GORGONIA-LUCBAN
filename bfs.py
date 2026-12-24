from collections import deque

from graph import build_graph


def bfs(graph, start, goal):
    """Return the route with the fewest roads, or None if there is none."""
    queue = deque([[start]])   # a line of routes waiting to be checked
    visited = {start}          # places we already added

    while queue:
        route = queue.popleft()        # take the oldest route
        place = route[-1]              # where that route ends

        if place == goal:
            return route

        for neighbor in graph[place]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(route + [neighbor])

    return None


if __name__ == "__main__":
    graph = build_graph()
    for start, goal in [("Cathedral", "Public Market"), ("Cathedral", "Capul Island")]:
        route = bfs(graph, start, goal)
        print(f"{start} to {goal}:", " -> ".join(route) if route else "No route found.")