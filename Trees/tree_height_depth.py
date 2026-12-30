
"""
Concept: Height and Depth of a Binary Tree

Depth:
Number of edges from root to a particular node.

Height:
Number of edges in the longest downward path
from a node to a leaf.

Tree Height:
Height of the root node.

Time Complexity:
Calculate Height: O(n)
Find Node Depth: O(n)

Space Complexity: O(h)
where h is the tree height (recursive call stack).
"""


# Define a tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Calculate height of a tree
def tree_height(root):

    if root is None:
        return -1

    left_height = tree_height(root.left)
    right_height = tree_height(root.right)

    return 1 + max(left_height, right_height)


# Find depth of a particular node
def find_depth(root, key, depth=0):

    if root is None:
        return -1

    if root.data == key:
        return depth

    left_result = find_depth(root.left, key, depth + 1)

    if left_result != -1:
        return left_result

    return find_depth(root.right, key, depth + 1)


# Main program
if __name__ == "__main__":

    # Create binary tree
    root = Node(10)

    root.left = Node(20)
    root.right = Node(30)

    root.left.left = Node(40)
    root.left.right = Node(50)

    root.right.right = Node(60)

    root.right.right.left = Node(70)

    print("Tree Height:", tree_height(root))

    print("Depth of node 10:", find_depth(root, 10))
    print("Depth of node 20:", find_depth(root, 20))
    print("Depth of node 40:", find_depth(root, 40))
    print("Depth of node 70:", find_depth(root, 70))

    print("Depth of node 100:", find_depth(root, 100))
