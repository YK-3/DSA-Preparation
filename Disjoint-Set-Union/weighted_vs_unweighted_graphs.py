
"""
Concept: Weighted vs Unweighted Graphs

Description:
An unweighted graph represents connections
without assigning costs to edges.

A weighted graph assigns a weight or cost
to every edge.

Example:
Vertices: A, B, C, D

Unweighted edges:
A-B, A-C, B-D

Weighted edges:
A-B (5), A-C (10), B-D (3)

Time Complexity:
Graph construction using adjacency list: O(V + E)
Space Complexity: O(V + E)
"""


# --------------------------------
# 1. UNWEIGHTED GRAPH
# --------------------------------

unweighted_graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"]
}

print("=== Unweighted Graph ===")

for vertex, neighbours in unweighted_graph.items():
    print(f"{vertex} -> {neighbours}")


# --------------------------------
# 2. WEIGHTED GRAPH
# --------------------------------

weighted_graph = {
    "A": [("B", 5), ("C", 10)],
    "B": [("A", 5), ("D", 3)],
    "C": [("A", 10)],
    "D": [("B", 3)]
}

print("\n=== Weighted Graph ===")

for vertex, neighbours in weighted_graph.items():
    print(f"{vertex} -> {neighbours}")


# --------------------------------
# 3. ACCESS EDGE WEIGHT
# --------------------------------

source = "A"
destination = "C"

for neighbour, weight in weighted_graph[source]:

    if neighbour == destination:
        print(
            f"\nWeight of edge {source}-{destination}:",
            weight
        )
        break


# --------------------------------
# 4. CALCULATE TOTAL EDGE WEIGHT
# --------------------------------

total_weight = 0

for vertex in weighted_graph:

    for neighbour, weight in weighted_graph[vertex]:

        # Count each undirected edge only once
        if vertex < neighbour:
            total_weight += weight

print("Total Weight of All Edges:", total_weight)
