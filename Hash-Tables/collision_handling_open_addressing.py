
"""
Concept: Collision Handling - Open Addressing

Open addressing resolves collisions by searching for
another available slot inside the hash table.

Techniques:
1. Linear Probing
2. Quadratic Probing
3. Double Hashing
"""


class HashTable:
    def __init__(self, size, method="linear"):
        self.size = size
        self.method = method
        self.table = [None] * size

    def hash1(self, key):
        return key % self.size

    def hash2(self, key):
        return 1 + (key % (self.size - 1))

    def get_index(self, key, attempt):
        if self.method == "linear":
            return (self.hash1(key) + attempt) % self.size

        elif self.method == "quadratic":
            return (self.hash1(key) + attempt ** 2) % self.size

        elif self.method == "double":
            return (
                self.hash1(key) + attempt * self.hash2(key)
            ) % self.size

        else:
            raise ValueError("Invalid probing method")

    def insert(self, key):
        for attempt in range(self.size):
            index = self.get_index(key, attempt)

            if self.table[index] is None:
                self.table[index] = key
                return index

            if self.table[index] == key:
                return index

        print(f"Table is full. Cannot insert {key}.")
        return None

    def search(self, key):
        for attempt in range(self.size):
            index = self.get_index(key, attempt)

            if self.table[index] is None:
                return None

            if self.table[index] == key:
                return index

        return None

    def display(self):
        for index, value in enumerate(self.table):
            print(f"Index {index}: {value}")


def demonstrate(method):
    print(f"\n========== {method.upper()} PROBING ==========")

    hash_table = HashTable(7, method)

    keys = [10, 17, 24, 31]

    for key in keys:
        index = hash_table.insert(key)
        print(f"Inserted {key} at index {index}")

    print("\nHash Table:")
    hash_table.display()

    print("\nSearch:")
    print(f"Key 24 found at index: {hash_table.search(24)}")


def main():
    demonstrate("linear")
    demonstrate("quadratic")
    demonstrate("double")


if __name__ == "__main__":
    main()
