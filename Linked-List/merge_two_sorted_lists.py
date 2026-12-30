
"""
Concept: Merge Two Sorted Linked Lists

Merge two sorted singly linked lists into one sorted list.

The implementation reuses the existing nodes instead
of creating new nodes for the merged result.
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


def merge_sorted_lists(head1, head2):
    dummy = Node(0)
    tail = dummy

    while head1 and head2:

        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next

        else:
            tail.next = head2
            head2 = head2.next

        tail = tail.next

    # Attach remaining nodes.
    if head1:
        tail.next = head1
    else:
        tail.next = head2

    return dummy.next


def main():
    list1 = LinkedList()
    list2 = LinkedList()

    for value in [10, 30, 50, 70]:
        list1.insert_at_end(value)

    for value in [20, 40, 60, 80]:
        list2.insert_at_end(value)

    print("FIRST SORTED LINKED LIST")
    list1.display()

    print("\nSECOND SORTED LINKED LIST")
    list2.display()

    merged_head = merge_sorted_lists(
        list1.head,
        list2.head
    )

    merged_list = LinkedList()
    merged_list.head = merged_head

    print("\nMERGED SORTED LINKED LIST")
    merged_list.display()


if __name__ == "__main__":
    main()
