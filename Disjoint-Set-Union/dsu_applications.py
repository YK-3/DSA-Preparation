
"""
Concept: Applications of Disjoint Set Union

Applications:
1. Kruskal's Minimum Spanning Tree
2. Cycle Detection in an Undirected Graph
3. Finding Connected Components

Time Complexity:
DSU operations: O(alpha(n)) amortized
Kruskal's Algorithm: O(E log E)
Cycle Detection: O(E * alpha(V))
Connected Components: O(V + E * alpha(V))
"""


class DSU:

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):

        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        return True


# ----------------------------------
# 1. KRUSKAL'S MINIMUM SPANNING TREE
# ----------------------------------

def kruskal(n, edges):

    dsu = DSU(n)
    mst = []
    total_cost = 0

    # Sort edges by weight
    edges.sort(key=lambda edge: edge[2])

    for u, v, weight in edges:

        if dsu.union(u, v):
            mst.append((u, v, weight))
            total_cost += weight

            if len(mst) == n - 1:
                break

    return mst, total_cost


# ----------------------------------
# 2. CYCLE DETECTION
# ----------------------------------

def has_cycle(n, edges):

    dsu = DSU(n)

    for u, v in edges:

        if not dsu.union(u, v):
            return True

    return False


# ----------------------------------
# 3. CONNECTED COMPONENTS
# ----------------------------------

def connected_components(n, edges):

    dsu = DSU(n)

    for u, v in edges:
        dsu.union(u, v)

    components = {}

    for node in range(n):
        root = dsu.find(node)
        components.setdefault(root, []).append(node)

    return list(components.values())


# ----------------------------------
# MAIN PROGRAM
# ----------------------------------

n = 4

weighted_edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

print("=== Kruskal's Minimum Spanning Tree ===")

mst, cost = kruskal(n, weighted_edges.copy())

for u, v, weight in mst:
    print(f"Edge: {u} - {v}, Weight: {weight}")

print("Total MST Cost:", cost)


print("\n=== Cycle Detection ===")

cycle_edges = [
    (0, 1),
    (1, 2),
    (2, 0)
]

print("Cycle Detected:", has_cycle(3, cycle_edges))


print("\n=== Connected Components ===")

component_edges = [
    (0, 1),
    (1, 2),
    (3, 4)
]

components = connected_components(6, component_edges)

print("Connected Components:", components)
print("Number of Components:", len(components))
