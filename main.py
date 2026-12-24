from bfs import bfs
from dfs import dfs
from graph import build_graph

ALGORITHMS = {"1": ("BFS", bfs), "2": ("DFS", dfs)}


def find_place(text, places):
    """Accept a number or a name. Return the place, or None if unknown."""
    text = text.strip()
    if text.isdecimal() and 1 <= int(text) <= len(places):
        return places[int(text) - 1]
    for place in places:
        if place.lower() == text.lower():
            return place
    return None


def ask_place(prompt, places):
    """Keep asking until the user gives a known place."""
    while True:
        place = find_place(input(prompt), places)
        if place:
            return place
        print("Unknown location. Enter a number or name from the list.")


def main():
    graph = build_graph()
    places = list(graph)

    while True:
        print("\nAvailable locations:")
        for number, place in enumerate(places, start=1):
            print(f"  {number}. {place}")

        start = ask_place("Starting point: ", places)
        goal = ask_place("Destination: ", places)

        choice = ""
        while choice not in ALGORITHMS:
            choice = input("Choose an algorithm (1. BFS, 2. DFS): ").strip()

        name, search = ALGORITHMS[choice]
        route = search(graph, start, goal)

        if route:
            print(f"\nRoute found using {name} ({len(route) - 1} roads):")
            print(" -> ".join(route))
        else:
            print(f"\nNo route exists from {start} to {goal}.")

        if input("\nSearch again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()