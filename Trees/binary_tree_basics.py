
"""
Concept: Binary Tree Basics

A Binary Tree is a tree data structure where
each node can have at most two children.

Each node contains:
1. Data
2. Left child
3. Right child

Operations:
1. Create nodes
2. Insert left child
3. Insert right child
4. Display tree structure

Time Complexity:
Node Creation: O(1)
Insert Child: O(1)
Display: O(n)

Space Complexity: O(n)
"""


# Define a tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Binary Tree implementation
class BinaryTree:
    def __init__(self, root_data):
        self.root = Node(root_data)

    # Insert left child
    def insert_left(self, parent, data):
        parent.left = Node(data)
        return parent.left

    # Insert right child
    def insert_right(self, parent, data):
        parent.right = Node(data)
        return parent.right

    # Display tree structure
    def display(self, node, level=0, position="Root"):
        if node is not None:

            print("  " * level + f"{position}: {node.data}")

            self.display(node.left, level + 1, "Left")
            self.display(node.right, level + 1, "Right")


# Main program
if __name__ == "__main__":

    # Create binary tree
    tree = BinaryTree(10)

    # Insert children
    left_child = tree.insert_left(tree.root, 20)
    right_child = tree.insert_right(tree.root, 30)

    tree.insert_left(left_child, 40)
    tree.insert_right(left_child, 50)

    tree.insert_left(right_child, 60)
    tree.insert_right(right_child, 70)

    # Display binary tree
    print("Binary Tree Structure:")
    tree.display(tree.root)
