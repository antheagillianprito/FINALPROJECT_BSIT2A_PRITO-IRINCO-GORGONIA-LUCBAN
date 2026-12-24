from graph import build_graph


def dfs(graph, start, goal):
    """Return a route (not always the shortest), or None if there is none."""
    stack = [[start]]          # a pile of routes waiting to be checked
    visited = set()            # places we already explored

    while stack:
        route = stack.pop()            # take the newest route
        place = route[-1]              # where that route ends

        if place == goal:
            return route

        if place not in visited:
            visited.add(place)
            # reversed, so the first neighbor in the list is tried first
            for neighbor in reversed(graph[place]):
                if neighbor not in visited:
                    stack.append(route + [neighbor])

    return None


if __name__ == "__main__":
    graph = build_graph()
    for start, goal in [("Cathedral", "Public Market"), ("Cathedral", "Capul Island")]:
        route = dfs(graph, start, goal)
        print(f"{start} to {goal}:", " -> ".join(route) if route else "No route found.")