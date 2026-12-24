# Catarman, Northern Samar (simplified).
# Connections are assumed from how close places are. Check them before submitting.
ROADS = [
    ("Provincial Hospital", "Freedom Park"),
    ("Provincial Hospital", "Central School Court"),
    ("Cathedral", "Freedom Park"),
    ("Cathedral", "578 Emporium"),
    ("Freedom Park", "Central School Court"),
    ("Freedom Park", "Collin's Coffee Shop"),
    ("Central School Court", "Turbanada Transport"),
    ("Turbanada Transport", "Collin's Coffee Shop"),
    ("Collin's Coffee Shop", "Verena's Restaurant"),
    ("Verena's Restaurant", "Anbero Inn"),
    ("Anbero Inn", "578 Emporium"),
    ("Anbero Inn", "GEO Hardware"),
    ("578 Emporium", "GV Hotel"),
    ("578 Emporium", "Jollibee"),
    ("GEO Hardware", "GV Hotel"),
    ("GEO Hardware", "Hilotin Spa"),
    ("GV Hotel", "Jollibee"),
    ("Jollibee", "Public Market"),
    ("Hilotin Spa", "Public Market"),
]

# No road connects this island, so it tests "no route found"
ISOLATED = ["Capul Island"]


def build_graph():
    """Turn the road list into {place: [neighbors]}."""
    graph = {}
    for a, b in ROADS:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)  # roads go both ways
    for place in ISOLATED:
        graph.setdefault(place, [])
    return graph


if __name__ == "__main__":
    graph = build_graph()
    print(f"{len(graph)} places\n")
    for place, neighbors in graph.items():
        print(f"{place}: {', '.join(neighbors) or '(no roads)'}")