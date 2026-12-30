
"""
Concept: Path Compression in Disjoint Set Union

Description:
Path compression optimizes the Find operation.

When finding the representative of an element,
all nodes along the search path are directly
connected to the root.

Time Complexity:
Amortized O(alpha(n)) per operation when
combined with union by rank or size.
"""


class DSU:

    def __init__(self, n):
        self.parent = list(range(n))

    # Find with Path Compression
    def find(self, x):

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    # Union operation
    def union(self, x, y):

        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            self.parent[root_y] = root_x

    # Display parent array
    def display(self):
        print("Parent Array:", self.parent)


# Main program

dsu = DSU(6)

# Manually create a chain to demonstrate compression
dsu.parent = [0, 0, 1, 2, 3, 4]

print("Before Path Compression:")
dsu.display()

print("\nRepresentative of node 5:", dsu.find(5))

print("\nAfter Path Compression:")
dsu.display()
