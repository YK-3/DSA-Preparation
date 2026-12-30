
"""
Concept: Trie Applications

Demonstrates:
1. Autocomplete
2. Spell Checker
3. Basic IP Routing using longest-prefix matching

Autocomplete:
Time: O(P + S)

Spell Checker:
Time: O(L)

IP Routing:
Time: O(32) per lookup for IPv4 prefixes.

L = word length
P = prefix length
S = number of Trie nodes visited while collecting suggestions.
"""


# --------------------------------------------------
# PART 1: AUTOCOMPLETE
# --------------------------------------------------

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Autocomplete:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for character in word:
            if character not in current.children:
                current.children[character] = TrieNode()

            current = current.children[character]

        current.is_end_of_word = True

    def suggest(self, prefix):
        current = self.root

        for character in prefix:
            if character not in current.children:
                return []

            current = current.children[character]

        suggestions = []

        def collect(node, word):
            if node.is_end_of_word:
                suggestions.append(word)

            for character in sorted(node.children):
                collect(node.children[character], word + character)

        collect(current, prefix)

        return suggestions


# --------------------------------------------------
# PART 2: SPELL CHECKER
# --------------------------------------------------

class SpellChecker:
    def __init__(self, dictionary):
        self.root = TrieNode()

        for word in dictionary:
            self.insert(word)

    def insert(self, word):
        current = self.root

        for character in word:
            if character not in current.children:
                current.children[character] = TrieNode()

            current = current.children[character]

        current.is_end_of_word = True

    def check_word(self, word):
        current = self.root

        for character in word:
            if character not in current.children:
                return False

            current = current.children[character]

        return current.is_end_of_word


# --------------------------------------------------
# PART 3: BASIC IP ROUTING
# --------------------------------------------------

class IPNode:
    def __init__(self):
        self.children = {}
        self.route = None


class IPRoutingTrie:
    def __init__(self):
        self.root = IPNode()

    @staticmethod
    def ip_to_binary(ip):
        """Convert an IPv4 address into a 32-bit binary string."""
        octets = ip.split(".")

        if len(octets) != 4:
            raise ValueError("Invalid IPv4 address")

        values = []

        for octet in octets:
            if not octet.isdigit():
                raise ValueError("Invalid IPv4 address")

            value = int(octet)

            if not 0 <= value <= 255:
                raise ValueError("Invalid IPv4 address")

            values.append(value)

        return "".join(format(value, "08b") for value in values)

    def insert_route(self, network, prefix_length, next_hop):
        if not 0 <= prefix_length <= 32:
            raise ValueError("Prefix length must be between 0 and 32")

        binary_ip = self.ip_to_binary(network)
        current = self.root

        for bit in binary_ip[:prefix_length]:
            if bit not in current.children:
                current.children[bit] = IPNode()

            current = current.children[bit]

        current.route = next_hop

    def lookup(self, ip):
        """Find the most specific matching route."""
        binary_ip = self.ip_to_binary(ip)
        current = self.root

        best_route = current.route

        for bit in binary_ip:
            if bit not in current.children:
                break

            current = current.children[bit]

            if current.route is not None:
                best_route = current.route

        return best_route


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

print("========== AUTOCOMPLETE ==========")

autocomplete = Autocomplete()

words = ["apple", "application", "apply", "app", "banana"]

for word in words:
    autocomplete.insert(word)

print("Prefix: app")
print("Suggestions:", autocomplete.suggest("app"))


print("\n========== SPELL CHECKER ==========")

dictionary = ["python", "programming", "developer", "computer"]

spell_checker = SpellChecker(dictionary)

test_words = ["python", "programming", "programer", "computer"]

for word in test_words:
    if spell_checker.check_word(word):
        print(f"{word}: Correct spelling")
    else:
        print(f"{word}: Word not found in dictionary")


print("\n========== IP ROUTING ==========")

router = IPRoutingTrie()

# Add network routes
router.insert_route("0.0.0.0", 0, "Default Gateway")
router.insert_route("192.168.0.0", 16, "Router A")
router.insert_route("192.168.1.0", 24, "Router B")
router.insert_route("10.0.0.0", 8, "Router C")

# Lookup destination IP addresses
destination_ips = [
    "192.168.1.25",
    "192.168.2.10",
    "10.1.2.3",
    "8.8.8.8"
]

for ip in destination_ips:
    route = router.lookup(ip)
    print(f"{ip} -> {route}")
