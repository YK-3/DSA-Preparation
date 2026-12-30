
"""
Concept: Circular Queue
Principle: FIFO (First In, First Out)

Operations:
1. Enqueue - Insert an element at the rear.
2. Dequeue - Remove an element from the front.
3. Peek - View the front element.
4. Display - Show queue elements.

Time Complexity:
Enqueue: O(1)
Dequeue: O(1)
Peek: O(1)
Display: O(n)

Space Complexity: O(n)
"""


class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # Insert an element
    def enqueue(self, value):
        if (self.rear + 1) % self.capacity == self.front:
            print("Queue is full!")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = value

        print(f"Enqueued: {value}")

    # Remove an element
    def dequeue(self):
        if self.front == -1:
            print("Queue is empty!")
            return None

        value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        print(f"Dequeued: {value}")
        return value

    # View the front element
    def peek(self):
        if self.front == -1:
            print("Queue is empty!")
            return None

        return self.queue[self.front]

    # Display queue elements in FIFO order
    def display(self):
        if self.front == -1:
            print("Queue is empty!")
            return

        print("Queue:", end=" ")

        index = self.front

        while True:
            print(self.queue[index], end=" ")

            if index == self.rear:
                break

            index = (index + 1) % self.capacity

        print()


# Main program
if __name__ == "__main__":
    queue = CircularQueue(5)

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)
    queue.enqueue(40)

    queue.display()

    queue.dequeue()
    queue.dequeue()

    queue.display()

    queue.enqueue(50)
    queue.enqueue(60)
    queue.enqueue(70)

    queue.display()

    print("Front element:", queue.peek())
