
"""
Concept: Two Pointer Technique

Description:
Find two numbers in a sorted array whose sum
equals the target value.

Example:
Input: [1, 2, 4, 6, 8, 9], target = 10
Output: (2, 8)

Time Complexity: O(n)
Space Complexity: O(1)
"""


def two_sum_sorted(arr, target):

    left = 0
    right = len(arr) - 1

    while left < right:

        current_sum = arr[left] + arr[right]

        if current_sum == target:
            return arr[left], arr[right]

        elif current_sum < target:
            left += 1

        else:
            right -= 1

    return None


# Main program
arr = [1, 2, 4, 6, 8, 9]
target = 10

result = two_sum_sorted(arr, target)

print("Array:", arr)
print("Target:", target)

if result:
    print("Pair Found:", result)
else:
    print("No Pair Found")
