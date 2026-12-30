
"""
Concept: Fenwick Tree / Binary Indexed Tree (BIT)

A Fenwick Tree efficiently supports:
1. Prefix Sum Query
2. Range Sum Query
3. Point Update

Important:
Fenwick Tree uses 1-based indexing internally.

Time Complexity:
Build Tree: O(n log n)
Prefix Sum: O(log n)
Range Sum: O(log n)
Point Update: O(log n)

Space Complexity: O(n)
"""


class FenwickTree:

    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (self.n + 1)

        # Build Fenwick Tree
        for index, value in enumerate(arr, start=1):
            self.update(index, value)

    # Update an element using 1-based index
    def update(self, index, value):

        while index <= self.n:

            self.tree[index] += value

            # Move to next responsible node
            index += index & -index

    # Calculate prefix sum from index 1 to index
    def prefix_sum(self, index):

        result = 0

        while index > 0:

            result += self.tree[index]

            # Move to parent node
            index -= index & -index

        return result

    # Calculate range sum
    def range_sum(self, left, right):

        if left < 1 or right > self.n or left > right:
            raise ValueError("Invalid range")

        return (
            self.prefix_sum(right)
            - self.prefix_sum(left - 1)
        )

    # Set an element to a new value
    def point_update(self, index, new_value, old_value):

        difference = new_value - old_value

        self.update(index, difference)


# Main program
if __name__ == "__main__":

    arr = [2, 4, 5, 7, 8, 9]

    fenwick = FenwickTree(arr)

    print("Original Array:", arr)

    print("Prefix Sum (1 to 3):",
          fenwick.prefix_sum(3))

    print("Prefix Sum (1 to 5):",
          fenwick.prefix_sum(5))

    print("Range Sum (2 to 4):",
          fenwick.range_sum(2, 4))

    # Update index 3 from 5 to 10
    fenwick.point_update(3, 10, arr[2])
    arr[2] = 10

    print("Updated Array:", arr)

    print("Prefix Sum after update:",
          fenwick.prefix_sum(3))

    print("Range Sum after update:",
          fenwick.range_sum(2, 4))
