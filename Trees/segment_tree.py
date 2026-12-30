
"""
Concept: Segment Tree

A Segment Tree efficiently supports:
1. Range Sum Query
2. Point Update

Time Complexity:
Build Tree: O(n)
Range Sum Query: O(log n)
Point Update: O(log n)

Space Complexity: O(n)
"""


class SegmentTree:

    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)

        if self.n > 0:
            self.build(arr, 0, 0, self.n - 1)

    # Build segment tree
    def build(self, arr, node, start, end):

        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2

        self.build(arr, 2 * node + 1, start, mid)
        self.build(arr, 2 * node + 2, mid + 1, end)

        self.tree[node] = (
            self.tree[2 * node + 1]
            + self.tree[2 * node + 2]
        )

    # Query sum in a given range
    def query(self, node, start, end, left, right):

        # No overlap
        if right < start or end < left:
            return 0

        # Complete overlap
        if left <= start and end <= right:
            return self.tree[node]

        # Partial overlap
        mid = (start + end) // 2

        left_sum = self.query(
            2 * node + 1, start, mid, left, right
        )

        right_sum = self.query(
            2 * node + 2, mid + 1, end, left, right
        )

        return left_sum + right_sum

    # Update an array element
    def update(self, node, start, end, index, value):

        if start == end:
            self.tree[node] = value
            return

        mid = (start + end) // 2

        if index <= mid:
            self.update(
                2 * node + 1, start, mid, index, value
            )
        else:
            self.update(
                2 * node + 2, mid + 1, end, index, value
            )

        self.tree[node] = (
            self.tree[2 * node + 1]
            + self.tree[2 * node + 2]
        )

    # Public range sum method
    def range_sum(self, left, right):

        if self.n == 0:
            raise ValueError("Cannot query an empty array")

        if left < 0 or right >= self.n or left > right:
            raise ValueError("Invalid query range")

        return self.query(
            0, 0, self.n - 1, left, right
        )

    # Public update method
    def point_update(self, index, value):

        if index < 0 or index >= self.n:
            raise IndexError("Invalid array index")

        self.update(
            0, 0, self.n - 1, index, value
        )


# Main program
if __name__ == "__main__":

    arr = [2, 4, 5, 7, 8, 9]

    segment_tree = SegmentTree(arr)

    print("Original Array:", arr)

    print("Sum from index 1 to 4:",
          segment_tree.range_sum(1, 4))

    print("Sum from index 0 to 2:",
          segment_tree.range_sum(0, 2))

    # Update index 2 from 5 to 10
    segment_tree.point_update(2, 10)
    arr[2] = 10

    print("Updated Array:", arr)

    print("Sum from index 1 to 4 after update:",
          segment_tree.range_sum(1, 4))
