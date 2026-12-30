
"""
Concept: Monotonic Stack

Find the Next Greater Element and Next Smaller Element
for every element in an array.

Next Greater Element:
The first greater element to the right.

Next Smaller Element:
The first smaller element to the right.

Time Complexity: O(n) for each function
Space Complexity: O(n)
"""


# Find Next Greater Element
def next_greater_element(arr):
    n = len(arr)
    result = [-1] * n
    stack = []

    for i in range(n):

        while stack and arr[i] > arr[stack[-1]]:
            index = stack.pop()
            result[index] = arr[i]

        stack.append(i)

    return result


# Find Next Smaller Element
def next_smaller_element(arr):
    n = len(arr)
    result = [-1] * n
    stack = []

    for i in range(n):

        while stack and arr[i] < arr[stack[-1]]:
            index = stack.pop()
            result[index] = arr[i]

        stack.append(i)

    return result


# Main program
if __name__ == "__main__":

    arr = [4, 5, 2, 10, 8]

    print("Array:", arr)

    nge = next_greater_element(arr)
    nse = next_smaller_element(arr)

    print("Next Greater Elements:", nge)
    print("Next Smaller Elements:", nse)
