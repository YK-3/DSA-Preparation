
"""
Concept: Hash Functions

A hash function maps a key to an index in a hash table.
This program demonstrates:
1. Integer hash function using modulo.
2. String hash function using a polynomial approach.
3. How different keys can produce the same index.
"""


def integer_hash(key, table_size):
    """Generate an index for an integer key."""
    return key % table_size


def string_hash(key, table_size):
    """Generate an index for a string using a polynomial hash."""
    hash_value = 0
    prime = 31

    for character in key:
        hash_value = (hash_value * prime + ord(character)) % table_size

    return hash_value


def main():
    table_size = 10

    print("INTEGER HASH FUNCTION")
    numbers = [12, 25, 37, 42, 55]

    for number in numbers:
        index = integer_hash(number, table_size)
        print(f"Key: {number}, Hash Index: {index}")

    print("\nSTRING HASH FUNCTION")
    words = ["apple", "banana", "grape", "orange"]

    for word in words:
        index = string_hash(word, table_size)
        print(f"Key: {word}, Hash Index: {index}")

    print("\nCOLLISION DEMONSTRATION")
    key1 = 12
    key2 = 22

    index1 = integer_hash(key1, table_size)
    index2 = integer_hash(key2, table_size)

    print(f"Key {key1} -> Index {index1}")
    print(f"Key {key2} -> Index {index2}")

    if index1 == index2:
        print("Collision detected!")


if __name__ == "__main__":
    main()
