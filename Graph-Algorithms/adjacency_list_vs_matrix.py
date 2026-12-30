
"""
Concept: Adjacency List vs Adjacency Matrix

Description:
Represent an undirected graph using:
1. Adjacency List
2. Adjacency Matrix

Vertices: 0, 1, 2, 3, 4
Edges: (0,1), (0,2), (1,3), (2,4)

Time Complexity:
Adjacency List Construction: O(V + E)
Adjacency Matrix Construction: O(V^2 + E)
"""

vertices = 5

edges = [
    (0, 1),
    (0, 2),
    (1, 3),
    (2, 4)
]


# --------------------------------
# 1. ADJACENCY LIST
# --------------------------------

adj_list = [[] for _ in range(vertices)]

for u, v in edges:
    adj_list[u].append(v)
    adj_list[v].append(u)

print("=== Adjacency List ===")

for vertex in range(vertices):
    print(f"{vertex}: {adj_list[vertex]}")


# --------------------------------
# 2. ADJACENCY MATRIX
# --------------------------------

adj_matrix = [
    [0] * vertices for _ in range(vertices)
]

for u, v in edges:
    adj_matrix[u][v] = 1
    adj_matrix[v][u] = 1

print("\n=== Adjacency Matrix ===")

for row in adj_matrix:
    print(row)


# --------------------------------
# 3. CHECK EDGE EXISTENCE
# --------------------------------

u, v = 0, 2

print("\nEdge Check:")

print(
    f"Adjacency List: {v} in adj_list[{u}] =",
    v in adj_list[u]
)

print(
    f"Adjacency Matrix: adj_matrix[{u}][{v}] =",
    adj_matrix[u][v]
)
