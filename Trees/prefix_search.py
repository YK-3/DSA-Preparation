
"""
Concept: Trie - Prefix Search

Demonstrates:
1. Inserting words into a Trie.
2. Finding all words matching a prefix.
3. Returning matching words in alphabetical order.

Time Complexity:
- Insert: O(L)
- Prefix search: O(P + K)

Space Complexity: O(N * L)

L = word length
P = prefix length
K = number of characters in matching words.
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for character in word:
            if character not in current.children:
                current.children[character] = TrieNode()

            current = current.children[character]

        current.is_end_of_word = True

    def find_prefix_node(self, prefix):
        """Return the node representing the prefix."""
        current = self.root

        for character in prefix:
            if character not in current.children:
                return None

            current = current.children[character]

        return current

    def search_by_prefix(self, prefix):
        """Return all words that start with the given prefix."""
        prefix_node = self.find_prefix_node(prefix)

        if prefix_node is None:
            return []

        results = []

        def collect_words(node, current_word):
            if node.is_end_of_word:
                results.append(current_word)

            for character in sorted(node.children):
                collect_words(
                    node.children[character],
                    current_word + character
                )

        collect_words(prefix_node, prefix)

        return results


# Create Trie
trie = Trie()

words = [
    "apple",
    "app",
    "application",
    "apply",
    "apt",
    "bat",
    "ball",
    "banana"
]

for word in words:
    trie.insert(word)

print("Stored words:", words)

# Search using different prefixes
prefixes = ["app", "ap", "ba", "ban", "cat"]

for prefix in prefixes:
    matches = trie.search_by_prefix(prefix)

    print(f"\nPrefix: {prefix}")
    if matches:
        print("Matching words:", matches)
    else:
        print("No matching words found.")
