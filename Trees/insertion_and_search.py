
"""
Concept: Trie - Insertion and Search

Demonstrates:
1. Inserting words into a Trie.
2. Searching for complete words.
3. Checking whether a prefix exists.

Time Complexity:
- Insert: O(L)
- Search: O(L)
- Prefix Search: O(L)

Space Complexity: O(N * L) in the worst case.

L = length of the word
N = number of inserted words
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        """Insert a word into the Trie."""
        current = self.root

        for character in word:
            if character not in current.children:
                current.children[character] = TrieNode()

            current = current.children[character]

        current.is_end_of_word = True

    def search(self, word):
        """Check whether a complete word exists."""
        current = self.root

        for character in word:
            if character not in current.children:
                return False

            current = current.children[character]

        return current.is_end_of_word

    def starts_with(self, prefix):
        """Check whether any word starts with the given prefix."""
        current = self.root

        for character in prefix:
            if character not in current.children:
                return False

            current = current.children[character]

        return True


# Create a Trie
trie = Trie()

# Insert words
words = ["apple", "app", "application", "bat", "ball"]

for word in words:
    trie.insert(word)

print("Inserted words:", words)

# Search complete words
print("\nWord Search:")
search_words = ["apple", "app", "application", "apples", "bat"]

for word in search_words:
    print(f"{word}: {trie.search(word)}")

# Search prefixes
print("\nPrefix Search:")
prefixes = ["app", "appl", "ba", "cat"]

for prefix in prefixes:
    print(f"{prefix}: {trie.starts_with(prefix)}")
