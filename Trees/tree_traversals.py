
"""
Concept: Binary Tree Traversals

Traversal Techniques:
1. Inorder:     Left -> Root -> Right
2. Preorder:    Root -> Left -> Right
3. Postorder:   Left -> Right -> Root
4. Level Order: Level by level using Queue

Time Complexity:
All traversals: O(n)

Space Complexity:
Recursive traversals: O(h) call stack
Level Order: O(w) queue, where w is maximum tree width.
"""


from collections import deque


# Define a tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Inorder Traversal
def inorder(root):

    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Preorder Traversal
def preorder(root):

    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Postorder Traversal
def postorder(root):

    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Level Order Traversal
def level_order(root):

    if root is None:
        return

    queue = deque([root])

    while queue:

        current = queue.popleft()

        print(current.data, end=" ")

        if current.left is not None:
            queue.append(current.left)

        if current.right is not None:
            queue.append(current.right)


# Main program
if __name__ == "__main__":

    # Create binary tree
    root = Node(10)

    root.left = Node(20)
    root.right = Node(30)

    root.left.left = Node(40)
    root.left.right = Node(50)

    root.right.left = Node(60)
    root.right.right = Node(70)

    print("Inorder Traversal:")
    inorder(root)

    print("\nPreorder Traversal:")
    preorder(root)

    print("\nPostorder Traversal:")
    postorder(root)

    print("\nLevel Order Traversal:")
    level_order(root)

    print()
