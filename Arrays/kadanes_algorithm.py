
"""
Concept: Kadane's Algorithm

Description:
Find the maximum sum of a contiguous subarray.

Example:
Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6

Maximum subarray: [4, -1, 2, 1]

Time Complexity: O(n)
Space Complexity: O(1)
"""


def kadanes_algorithm(arr):

    if not arr:
        return None

    current_sum = arr[0]
    max_sum = arr[0]

    for i in range(1, len(arr)):

        # Decide whether to extend or start a new subarray
        current_sum = max(arr[i], current_sum + arr[i])

        # Update maximum sum
        max_sum = max(max_sum, current_sum)

    return max_sum


# Main program
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

result = kadanes_algorithm(arr)

print("Array:", arr)
print("Maximum Subarray Sum:", result)
