
"""
Concept: Prefix Sum and Difference Array

Prefix Sum:
Used to calculate range sums efficiently.

Difference Array:
Used to perform range updates efficiently.

Time Complexity:
Prefix Sum construction: O(n)
Range Sum Query: O(1)
Difference Array construction: O(n)
"""

# -------------------------------
# 1. PREFIX SUM
# -------------------------------

arr = [2, 4, 6, 8, 10]

prefix = [0] * (len(arr) + 1)

for i in range(len(arr)):
    prefix[i + 1] = prefix[i] + arr[i]


def range_sum(left, right):
    return prefix[right + 1] - prefix[left]


print("Original Array:", arr)
print("Prefix Sum:", prefix)
print("Range Sum (1 to 3):", range_sum(1, 3))


# -------------------------------
# 2. DIFFERENCE ARRAY
# -------------------------------

arr = [1, 2, 3, 4, 5]
n = len(arr)

diff = [0] * (n + 1)

diff[0] = arr[0]

for i in range(1, n):
    diff[i] = arr[i] - arr[i - 1]


def range_update(left, right, value):
    diff[left] += value
    if right + 1 < n:
        diff[right + 1] -= value


# Add 10 to elements from index 1 to 3
range_update(1, 3, 10)

updated_arr = [0] * n
updated_arr[0] = diff[0]

for i in range(1, n):
    updated_arr[i] = updated_arr[i - 1] + diff[i]


print("\nOriginal Array: [1, 2, 3, 4, 5]")
print("Updated Array:", updated_arr)
