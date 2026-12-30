
"""
Concept: Sliding Window Technique

Description:
Find the maximum sum of a contiguous subarray
of a fixed size k.

Example:
Input: [2, 1, 5, 1, 3, 2], k = 3
Output: 9

Time Complexity: O(n)
Space Complexity: O(1)
"""


def max_subarray_sum(arr, k):

    if k <= 0 or k > len(arr):
        return None

    # Calculate the first window sum
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide the window across the array
    for i in range(k, len(arr)):

        # Remove the outgoing element
        window_sum -= arr[i - k]

        # Add the incoming element
        window_sum += arr[i]

        max_sum = max(max_sum, window_sum)

    return max_sum


# Main program
arr = [2, 1, 5, 1, 3, 2]
k = 3

result = max_subarray_sum(arr, k)

print("Array:", arr)
print("Window Size:", k)
print("Maximum Subarray Sum:", result)
