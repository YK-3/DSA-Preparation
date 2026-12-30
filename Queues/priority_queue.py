
"""
Concept: Priority Queue (Heap-backed)

A priority queue processes elements based on priority.

In this example:
- Lower priority number = Higher priority.
- The element with the smallest priority is removed first.

Operations:
1. Insert an element
2. Remove highest-priority element
3. View highest-priority element

Time Complexity:
Insert: O(log n)
Remove: O(log n)
Peek: O(1)

Space Complexity: O(n)
"""

import heapq


class PriorityQueue:
    def __init__(self):
        self.items = []

    # Insert an element with priority
    def enqueue(self, priority, value):
        heapq.heappush(self.items, (priority, value))
        print(f"Inserted: {value} (Priority: {priority})")

    # Remove the highest-priority element
    def dequeue(self):
        if not self.items:
            print("Priority Queue is empty!")
            return None

        priority, value = heapq.heappop(self.items)
        print(f"Removed: {value} (Priority: {priority})")

        return value

    # View the highest-priority element
    def peek(self):
        if not self.items:
            print("Priority Queue is empty!")
            return None

        priority, value = self.items[0]
        return value

    # Display all elements in priority order
    def display(self):
        if not self.items:
            print("Priority Queue is empty!")
            return

        print("Priority Queue:", sorted(self.items))


# Main program
if __name__ == "__main__":
    pq = PriorityQueue()

    pq.enqueue(3, "Task C")
    pq.enqueue(1, "Task A")
    pq.enqueue(2, "Task B")

    pq.display()

    print("Highest-priority element:", pq.peek())

    pq.dequeue()
    pq.dequeue()

    pq.display()
