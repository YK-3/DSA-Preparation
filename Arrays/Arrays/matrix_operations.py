
"""
Concept: 2D Arrays / Matrix Operations

Description:
Demonstrates common matrix operations:
1. Matrix traversal
2. Matrix addition
3. Matrix transpose
4. Matrix multiplication

Time Complexity:
Traversal: O(rows * columns)
Addition: O(rows * columns)
Transpose: O(rows * columns)
Multiplication: O(rows * columns * common_dimension)
"""


# Two matrices
A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8, 9],
    [10, 11, 12]
]


# 1. Matrix Traversal
print("Matrix A:")

for row in A:
    for element in row:
        print(element, end=" ")
    print()


# 2. Matrix Addition
rows = len(A)
cols = len(A[0])

addition = [
    [A[i][j] + B[i][j] for j in range(cols)]
    for i in range(rows)
]

print("\nMatrix Addition:")

for row in addition:
    print(row)


# 3. Matrix Transpose
transpose = [
    [A[i][j] for i in range(rows)]
    for j in range(cols)
]

print("\nMatrix Transpose:")

for row in transpose:
    print(row)


# 4. Matrix Multiplication
# A is 2x3 and C is 3x2

C = [
    [1, 2],
    [3, 4],
    [5, 6]
]

result = [
    [0 for _ in range(len(C[0]))]
    for _ in range(rows)
]

for i in range(rows):
    for j in range(len(C[0])):
        for k in range(cols):
            result[i][j] += A[i][k] * C[k][j]

print("\nMatrix Multiplication:")

for row in result:
    print(row)
