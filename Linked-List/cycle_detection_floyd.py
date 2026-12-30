
"""
Concept: Cycle Detection - Floyd's Tortoise and Hare

Slow pointer moves one step.
Fast pointer moves two steps.

If both pointers meet, a cycle exists.
Otherwise, the linked list has no cycle.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def create_cycle(self, position):
        """
        Connect the last node to the node at the given
        zero-based position.
        """
        if self.head is None:
            return

        target = None
        current = self.head
        index = 0

        while current.next:
            if index == position:
                target = current

            current = current.next
            index += 1

        if index == position:
            target = current

        if target is not None:
            current.next = target

    def detect_cycle(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False


def main():
    # Example 1: Linked list without a cycle
    list1 = LinkedList()

    for value in [10, 20, 30, 40, 50]:
        list1.insert_at_end(value)

    print("EXAMPLE 1: WITHOUT CYCLE")
    print("Cycle detected:", list1.detect_cycle())

    # Example 2: Linked list with a cycle
    list2 = LinkedList()

    for value in [10, 20, 30, 40, 50]:
        list2.insert_at_end(value)

    # Connect the last node to the node at index 2 (value 30).
    list2.create_cycle(2)

    print("\nEXAMPLE 2: WITH CYCLE")
    print("Cycle detected:", list2.detect_cycle())


if __name__ == "__main__":
    main()
