
"""
Concept: Disjoint Set Union (DSU)
Union by Rank and Union by Size

Description:
DSU manages a collection of disjoint sets.

Union by Rank:
Attach the tree with smaller rank under
the tree with larger rank.

Union by Size:
Attach the smaller set under the larger set.

Time Complexity:
Find: O(log n) without path compression
Union: O(log n) without path compression
"""


class DSU:

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.size = [1] * n

    # Find operation
    def find(self, x):

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    # Union by Rank
    def union_by_rank(self, x, y):

        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y

        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x

        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True

    # Union by Size
    def union_by_size(self, x, y):

        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.size[root_x] < self.size[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]

        return True


# Main program

print("=== Union by Rank ===")

dsu1 = DSU(5)

dsu1.union_by_rank(0, 1)
dsu1.union_by_rank(1, 2)
dsu1.union_by_rank(3, 4)

print("Are 0 and 2 connected?",
      dsu1.find(0) == dsu1.find(2))

print("Are 0 and 4 connected?",
      dsu1.find(0) == dsu1.find(4))


print("\n=== Union by Size ===")

dsu2 = DSU(5)

dsu2.union_by_size(0, 1)
dsu2.union_by_size(1, 2)
dsu2.union_by_size(3, 4)

print("Are 0 and 2 connected?",
      dsu2.find(0) == dsu2.find(2))

print("Are 0 and 4 connected?",
      dsu2.find(0) == dsu2.find(4))

print("Size of set containing 0:", dsu2.size[dsu2.find(0)])
