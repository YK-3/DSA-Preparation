
"""
Concept: Array Rotation

Description:
Rotate an array to the left or right by k positions.

Example:
Input: [1, 2, 3, 4, 5], k = 2

Left Rotation:  [3, 4, 5, 1, 2]
Right Rotation: [4, 5, 1, 2, 3]

Time Complexity: O(n)
Space Complexity: O(n)
"""


def left_rotate(arr, k):

    if not arr:
        return []

    k = k % len(arr)

    return arr[k:] + arr[:k]


def right_rotate(arr, k):

    if not arr:
        return []

    k = k % len(arr)

    return arr[-k:] + arr[:-k] if k else arr.copy()


# Main program
arr = [1, 2, 3, 4, 5]
k = 2

left_result = left_rotate(arr, k)
right_result = right_rotate(arr, k)

print("Original Array:", arr)
print("Rotation Positions:", k)
print("Left Rotation:", left_result)
print("Right Rotation:", right_result)
