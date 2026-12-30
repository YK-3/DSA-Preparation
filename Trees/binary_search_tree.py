
"""
Concept: Binary Search Tree (BST)

BST Property:
- Left child contains smaller values.
- Right child contains greater values.

Operations:
1. Insert
2. Search
3. Delete
4. Inorder Traversal

Time Complexity:
Average Insert: O(log n)
Average Search: O(log n)
Average Delete: O(log n)

Worst-case Insert/Search/Delete: O(n)

Space Complexity:
O(n) for tree storage.
Recursive operations use O(h) call stack space,
where h is the height of the tree.
"""


# Define a tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):
        self.root = None

    # Insert a value
    def insert(self, root, data):

        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)

        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # Search for a value
    def search(self, root, key):

        if root is None or root.data == key:
            return root

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Find minimum value node
    def find_min(self, root):

        while root.left is not None:
            root = root.left

        return root

    # Delete a value
    def delete(self, root, key):

        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:

            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            successor = self.find_min(root.right)

            root.data = successor.data

            root.right = self.delete(
                root.right, successor.data
            )

        return root

    # Inorder traversal
    def inorder(self, root):

        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Main program
if __name__ == "__main__":

    bst = BinarySearchTree()

    values = [50, 30, 70, 20, 40, 60, 80]

    # Insert values
    for value in values:
        bst.root = bst.insert(bst.root, value)

    print("Inorder Traversal:")
    bst.inorder(bst.root)

    # Search for a value
    key = 40

    result = bst.search(bst.root, key)

    if result:
        print(f"\n{key} found in BST")
    else:
        print(f"\n{key} not found in BST")

    # Delete a value
    bst.root = bst.delete(bst.root, 30)

    print("After deleting 30:")
    bst.inorder(bst.root)
    print()
