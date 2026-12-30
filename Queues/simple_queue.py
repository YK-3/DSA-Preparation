
"""
Concept: Simple Queue
Principle: FIFO (First In, First Out)

Operations:
1. Enqueue - Insert an element at the rear.
2. Dequeue - Remove an element from the front.
3. Peek - View the front element.
4. is_empty - Check whether the queue is empty.
5. Display - Show all queue elements.

Time Complexity:
Enqueue: O(1) amortized
Dequeue: O(1)
Peek: O(1)
Display: O(n)

Space Complexity: O(n)
"""


class SimpleQueue:
    def __init__(self):
        self.items = []
        self.front = 0

    # Insert an element at the rear
    def enqueue(self, value):
        self.items.append(value)
        print(f"Enqueued: {value}")

    # Remove an element from the front
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty!")
            return None

        value = self.items[self.front]
        self.front += 1

        print(f"Dequeued: {value}")
        return value

    # Return the front element
    def peek(self):
        if self.is_empty():
            print("Queue is empty!")
            return None

        return self.items[self.front]

    # Check whether queue is empty
    def is_empty(self):
        return self.front == len(self.items)

    # Display queue elements
    def display(self):
        if self.is_empty():
            print("Queue is empty!")
        else:
            print("Queue:", self.items[self.front:])


# Main program
if __name__ == "__main__":
    queue = SimpleQueue()

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    queue.display()

    queue.dequeue()

    print("Front element:", queue.peek())

    queue.display()

    print("Is queue empty?", queue.is_empty())
