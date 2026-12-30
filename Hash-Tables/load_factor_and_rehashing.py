
"""
Concept: Load Factor and Rehashing

Load Factor = Number of Stored Elements / Table Capacity

When the load factor exceeds the threshold,
the hash table expands and redistributes its elements.
"""


class HashTable:
    def __init__(self, capacity=4, load_threshold=0.75):
        self.capacity = capacity
        self.load_threshold = load_threshold
        self.size = 0
        self.table = [[] for _ in range(capacity)]

    def hash_function(self, key):
        return hash(key) % self.capacity

    def load_factor(self):
        return self.size / self.capacity

    def insert(self, key, value):
        index = self.hash_function(key)

        # Update an existing key instead of adding a duplicate.
        for i, (existing_key, _) in enumerate(self.table[index]):
            if existing_key == key:
                self.table[index][i] = (key, value)
                return

        self.table[index].append((key, value))
        self.size += 1

        if self.load_factor() > self.load_threshold:
            self.rehash()

    def search(self, key):
        index = self.hash_function(key)

        for existing_key, value in self.table[index]:
            if existing_key == key:
                return value

        return None

    def rehash(self):
        old_table = self.table

        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0

        for chain in old_table:
            for key, value in chain:
                self.insert_without_rehash(key, value)

        print(f"Rehashing completed. New capacity: {self.capacity}")

    def insert_without_rehash(self, key, value):
        index = self.hash_function(key)
        self.table[index].append((key, value))
        self.size += 1

    def display(self):
        print(f"Capacity: {self.capacity}")
        print(f"Number of elements: {self.size}")
        print(f"Load factor: {self.load_factor():.2f}")

        for index, chain in enumerate(self.table):
            print(f"Index {index}: {chain}")


def main():
    hash_table = HashTable(capacity=4, load_threshold=0.75)

    print("INSERTING ELEMENTS")

    entries = [
        (10, "Apple"),
        (20, "Banana"),
        (30, "Cherry"),
        (40, "Mango"),
        (50, "Orange")
    ]

    for key, value in entries:
        print(f"\nInserting: {key} -> {value}")
        hash_table.insert(key, value)
        print(f"Current load factor: {hash_table.load_factor():.2f}")

    print("\nFINAL HASH TABLE")
    hash_table.display()

    print("\nSEARCH OPERATION")
    print("Key 30:", hash_table.search(30))
    print("Key 50:", hash_table.search(50))


if __name__ == "__main__":
    main()
