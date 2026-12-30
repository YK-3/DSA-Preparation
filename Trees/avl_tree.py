
"""
Concept: AVL Tree (Self-Balancing Binary Search Tree)

AVL Tree maintains balance after every insertion.

Balance Factor:
Height(Left Subtree) - Height(Right Subtree)

Allowed Balance Factors: -1, 0, 1

Rotations:
1. LL - Right Rotation
2. RR - Left Rotation
3. LR - Left Rotation + Right Rotation
4. RL - Right Rotation + Left Rotation

Time Complexity:
Search: O(log n)
Insertion: O(log n)
Rotation: O(1)

Space Complexity:
O(n) for tree storage.
O(log n) recursive call stack for AVL operations.
"""


# Define a tree node
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    # Get node height
    def get_height(self, node):
        if node is None:
            return 0

        return node.height

    # Calculate balance factor
    def get_balance(self, node):
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

    # Right rotation
    def right_rotate(self, y):

        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        # Update heights
        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        x.height = 1 + max(
            self.get_height(x.left),
            self.get_height(x.right)
        )

        return x

    # Left rotation
    def left_rotate(self, x):

        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        # Update heights
        x.height = 1 + max(
            self.get_height(x.left),
            self.get_height(x.right)
        )

        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        return y

    # Insert a key
    def insert(self, root, key):

        # Normal BST insertion
        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self.insert(root.left, key)

        elif key > root.key:
            root.right = self.insert(root.right, key)

        else:
            return root

        # Update height
        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right)
        )

        # Check balance factor
        balance = self.get_balance(root)

        # LL Case
        if balance > 1 and key < root.left.key:
            print("LL Rotation")
            return self.right_rotate(root)

        # RR Case
        if balance < -1 and key > root.right.key:
            print("RR Rotation")
            return self.left_rotate(root)

        # LR Case
        if balance > 1 and key > root.left.key:
            print("LR Rotation")
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL Case
        if balance < -1 and key < root.right.key:
            print("RL Rotation")
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Search a key
    def search(self, root, key):

        if root is None or root.key == key:
            return root

        if key < root.key:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Inorder traversal
    def inorder(self, root):

        if root is not None:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)


# Main program
if __name__ == "__main__":

    tree = AVLTree()
    root = None

    values = [10, 20, 30, 40, 50, 25]

    for value in values:
        root = tree.insert(root, value)

    print("\nInorder Traversal:")
    tree.inorder(root)

    print("\nRoot Node:", root.key)

    key = 25

    if tree.search(root, key):
        print(f"{key} found in AVL Tree")
    else:
        print(f"{key} not found in AVL Tree")

    print("Root Balance Factor:", tree.get_balance(root))
