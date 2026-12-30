
"""
Concept: Linked List Reversal

Demonstrates:
1. Iterative reversal
2. Recursive reversal

Both methods reverse the links between nodes
without creating a new linked list.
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

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # Iterative reversal
    def reverse_iterative(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next

            current.next = previous

            previous = current
            current = next_node

        self.head = previous

    # Recursive reversal
    def reverse_recursive(self, current):
        if current is None or current.next is None:
            return current

        new_head = self.reverse_recursive(current.next)

        current.next.next = current
        current.next = None

        return new_head


def main():
    linked_list = LinkedList()

    for value in [10, 20, 30, 40, 50]:
        linked_list.insert_at_end(value)

    print("ORIGINAL LINKED LIST")
    linked_list.display()

    print("\nITERATIVE REVERSAL")
    linked_list.reverse_iterative()
    linked_list.display()

    print("\nRECURSIVE REVERSAL")
    linked_list.head = linked_list.reverse_recursive(linked_list.head)
    linked_list.display()


if __name__ == "__main__":
    main()
