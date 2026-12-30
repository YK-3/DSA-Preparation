
"""
Concept: Directed vs Undirected Graphs

Description:
Directed Graph:
Edges have a specific direction (u -> v).

Undirected Graph:
Edges have no direction (u -- v).

Example:
Vertices: A, B, C, D

Directed edges:
A -> B, A -> C, B -> D

Undirected edges:
A -- B, A -- C, B -- D

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""


# --------------------------------
# 1. DIRECTED GRAPH
# --------------------------------

directed_graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": [],
    "D": []
}

print("=== Directed Graph ===")

for vertex, neighbours in directed_graph.items():
    print(f"{vertex} -> {neighbours}")


# --------------------------------
# 2. UNDIRECTED GRAPH
# --------------------------------

vertices = ["A", "B", "C", "D"]

edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D")
]

undirected_graph = {vertex: [] for vertex in vertices}

for u, v in edges:
    undirected_graph[u].append(v)
    undirected_graph[v].append(u)

print("\n=== Undirected Graph ===")

for vertex, neighbours in undirected_graph.items():
    print(f"{vertex} -> {neighbours}")


# --------------------------------
# 3. CHECK CONNECTIONS
# --------------------------------

print("\n=== Connection Checks ===")

print("Directed: A -> B:",
      "B" in directed_graph["A"])

print("Directed: B -> A:",
      "A" in directed_graph["B"])

print("Undirected: A -- B:",
      "B" in undirected_graph["A"])

print("Undirected: B -- A:",
      "A" in undirected_graph["B"])
