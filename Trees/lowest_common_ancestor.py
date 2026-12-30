
"""
Concept: Lowest Common Ancestor (LCA)

Find the lowest common ancestor of two nodes
in a Binary Tree.

Time Complexity: O(n)
Space Complexity: O(h), where h is tree height.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def find_node(root, target):
    """Check whether a target value exists in the tree."""
    if root is None:
        return False

    if root.data == target:
        return True

    return (
        find_node(root.left, target)
        or find_node(root.right, target)
    )


def lowest_common_ancestor(root, p, q):
    """Return the LCA node for values p and q."""
    if root is None:
        return None

    # If the current node matches either target
    if root.data == p or root.data == q:
        return root

    left_result = lowest_common_ancestor(root.left, p, q)
    right_result = lowest_common_ancestor(root.right, p, q)

    # Targets found in different subtrees
    if left_result and right_result:
        return root

    # Otherwise, return the non-empty result
    return left_result if left_result else right_result


def find_lca(root, p, q):
    """Ensure both target nodes exist before returning the LCA."""
    if not find_node(root, p) or not find_node(root, q):
        return None

    return lowest_common_ancestor(root, p, q)


# Create a sample binary tree
#
#           10
#         /    \
#        20     30
#       / \    / \
#      40  50  60 70

root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)


# Test LCA
test_cases = [(40, 50), (40, 60), (20, 40), (60, 70), (40, 100)]

for p, q in test_cases:
    result = find_lca(root, p, q)

    if result:
        print(f"LCA of {p} and {q}: {result.data}")
    else:
        print(f"LCA of {p} and {q}: Not found")
