
"""
Concept: Finding Middle Element of a Linked List

Uses the Slow and Fast Pointer Technique.

Slow pointer moves one step.
Fast pointer moves two steps.

When fast reaches the end, slow points to the middle.
For even-length lists, returns the second middle node.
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

    def find_middle(self):
        if self.head is None:
            return None

        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


def main():
    linked_list = LinkedList()

    print("ODD NUMBER OF NODES")
    for value in [10, 20, 30, 40, 50]:
        linked_list.insert_at_end(value)

    linked_list.display()
    print("Middle element:", linked_list.find_middle())

    print("\nEVEN NUMBER OF NODES")
    linked_list = LinkedList()

    for value in [10, 20, 30, 40, 50, 60]:
        linked_list.insert_at_end(value)

    linked_list.display()
    print("Middle element:", linked_list.find_middle())

    print("\nEMPTY LINKED LIST")
    linked_list = LinkedList()
    print("Middle element:", linked_list.find_middle())


if __name__ == "__main__":
    main()
