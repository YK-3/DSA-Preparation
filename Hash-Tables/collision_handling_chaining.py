
"""
Concept: Collision Handling - Chaining

Multiple keys can generate the same hash index.
Chaining handles collisions by storing multiple key-value
pairs in a list at each index.
"""


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)

        # Update the value if the key already exists.
        for i, (existing_key, _) in enumerate(self.table[index]):
            if existing_key == key:
                self.table[index][i] = (key, value)
                return

        self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_function(key)

        for existing_key, value in self.table[index]:
            if existing_key == key:
                return value

        return None

    def delete(self, key):
        index = self.hash_function(key)

        for i, (existing_key, _) in enumerate(self.table[index]):
            if existing_key == key:
                del self.table[index][i]
                return True

        return False

    def display(self):
        for index, chain in enumerate(self.table):
            print(f"Index {index}: {chain}")


def main():
    hash_table = HashTable(5)

    print("INSERTING KEY-VALUE PAIRS")
    hash_table.insert(10, "Apple")
    hash_table.insert(15, "Banana")
    hash_table.insert(20, "Cherry")
    hash_table.insert(7, "Mango")

    print("\nHASH TABLE")
    hash_table.display()

    print("\nSEARCH OPERATION")
    print("Key 15:", hash_table.search(15))
    print("Key 7:", hash_table.search(7))
    print("Key 25:", hash_table.search(25))

    print("\nDELETE OPERATION")
    print("Deleting key 15:", hash_table.delete(15))

    print("\nHASH TABLE AFTER DELETION")
    hash_table.display()


if __name__ == "__main__":
    main()
