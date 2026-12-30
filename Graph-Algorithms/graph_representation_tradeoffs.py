
"""
Concept: Graph Representation Trade-offs

Compare:
1. Adjacency List
2. Adjacency Matrix

Operations:
- Add an edge
- Check whether an edge exists
- Find neighbours
- Display graph

Time Complexity:
Adjacency List:
  Add edge: O(1)
  Check edge: O(degree)

Adjacency Matrix:
  Add edge: O(1)
  Check edge: O(1)
"""


class GraphAdjacencyList:

    def __init__(self, vertices):
        self.graph = {i: [] for i in range(vertices)}

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def has_edge(self, u, v):
        return v in self.graph[u]

    def neighbours(self, vertex):
        return self.graph[vertex]

    def display(self):
        for vertex, neighbours in self.graph.items():
            print(f"{vertex}: {neighbours}")


class GraphAdjacencyMatrix:

    def __init__(self, vertices):
        self.graph = [
            [0] * vertices for _ in range(vertices)
        ]

    def add_edge(self, u, v):
        self.graph[u][v] = 1
        self.graph[v][u] = 1

    def has_edge(self, u, v):
        return self.graph[u][v] == 1

    def neighbours(self, vertex):
        return [
            i for i, value in enumerate(self.graph[vertex])
            if value == 1
        ]

    def display(self):
        for row in self.graph:
            print(row)


# Main program

vertices = 4
edges = [(0, 1), (0, 2), (1, 3)]

list_graph = GraphAdjacencyList(vertices)
matrix_graph = GraphAdjacencyMatrix(vertices)

for u, v in edges:
    list_graph.add_edge(u, v)
    matrix_graph.add_edge(u, v)


print("=== Adjacency List ===")
list_graph.display()

print("\n=== Adjacency Matrix ===")
matrix_graph.display()

print("\n=== Edge Existence ===")
print("List: Edge 0-2:", list_graph.has_edge(0, 2))
print("Matrix: Edge 0-2:", matrix_graph.has_edge(0, 2))

print("\n=== Neighbours of Vertex 0 ===")
print("List:", list_graph.neighbours(0))
print("Matrix:", matrix_graph.neighbours(0))


print("\n=== Complexity Comparison ===")
print("Adjacency List Space: O(V + E)")
print("Adjacency Matrix Space: O(V^2)")
print("Adjacency List Edge Check: O(degree)")
print("Adjacency Matrix Edge Check: O(1)")
