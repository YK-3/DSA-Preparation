
"""
Concept: Deque (Double-Ended Queue)

A Deque allows insertion and deletion from both ends.

Operations:
1. Insert at front
2. Insert at rear
3. Delete from front
4. Delete from rear
5. Display elements

Time Complexity:
Insert Front: O(1)
Insert Rear: O(1)
Delete Front: O(1)
Delete Rear: O(1)
Display: O(n)

Space Complexity: O(n)
"""

from collections import deque


class DequeImplementation:
    def __init__(self):
        self.items = deque()

    # Insert element at the front
    def insert_front(self, value):
        self.items.appendleft(value)
        print(f"Inserted at front: {value}")

    # Insert element at the rear
    def insert_rear(self, value):
        self.items.append(value)
        print(f"Inserted at rear: {value}")

    # Delete element from the front
    def delete_front(self):
        if not self.items:
            print("Deque is empty!")
            return None

        value = self.items.popleft()
        print(f"Deleted from front: {value}")
        return value

    # Delete element from the rear
    def delete_rear(self):
        if not self.items:
            print("Deque is empty!")
            return None

        value = self.items.pop()
        print(f"Deleted from rear: {value}")
        return value

    # Display deque elements
    def display(self):
        if not self.items:
            print("Deque is empty!")
        else:
            print("Deque:", list(self.items))


# Main program
if __name__ == "__main__":
    dq = DequeImplementation()

    dq.insert_rear(10)
    dq.insert_rear(20)

    dq.insert_front(5)
    dq.insert_front(1)

    dq.display()

    dq.delete_front()
    dq.delete_rear()

    dq.display()

    dq.insert_rear(30)

    dq.display()
