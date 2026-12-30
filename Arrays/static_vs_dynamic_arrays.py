
"""
Concept: Static vs Dynamic Arrays

Static Array:
- Has a fixed capacity.
- Cannot grow automatically.

Dynamic Array:
- Can grow when additional elements are inserted.
- Python lists behave like dynamic arrays.
"""


class StaticArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.size = 0

    def insert(self, value):
        if self.size == self.capacity:
            print("Static Array is full!")
            return

        self.data[self.size] = value
        self.size += 1

    def display(self):
        print(self.data[:self.size])


class DynamicArray:
    def __init__(self):
        self.data = []
    
    def insert(self, value):
        self.data.append(value)

    def display(self):
        print(self.data)


def main():
    print("========== STATIC ARRAY ==========")

    static_array = StaticArray(3)

    static_array.insert(10)
    static_array.insert(20)
    static_array.insert(30)
    static_array.insert(40)

    print("Static Array Elements:")
    static_array.display()

    print("\n========== DYNAMIC ARRAY ==========")

    dynamic_array = DynamicArray()

    dynamic_array.insert(10)
    dynamic_array.insert(20)
    dynamic_array.insert(30)
    dynamic_array.insert(40)
    dynamic_array.insert(50)

    print("Dynamic Array Elements:")
    dynamic_array.display()


if __name__ == "__main__":
    main()
