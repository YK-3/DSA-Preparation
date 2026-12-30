
"""
Concept: Doubly Linked List

Each node contains:
1. Previous pointer
2. Data
3. Next pointer

Operations:
1. Insert at beginning
2. Insert at end
3. Delete a node
4. Forward traversal
5. Backward traversal
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.tail is None:
            self.head = self.tail = new_node
            return

        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def delete(self, data):
        current = self.head

        while current:
            if current.data == data:

                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                return True

            current = current.next

        return False

    def display_forward(self):
        current = self.head

        while current:
            print(current.data, end="")

            if current.next:
                print(" <-> ", end="")

            current = current.next

        print(" -> None")

    def display_backward(self):
        current = self.tail

        while current:
            print(current.data, end="")

            if current.prev:
                print(" <-> ", end="")

            current = current.prev

        print(" -> None")


def main():
    dll = DoublyLinkedList()

    print("INSERT AT END")
    dll.insert_at_end(10)
    dll.insert_at_end(20)
    dll.insert_at_end(30)
    dll.display_forward()

    print("\nINSERT AT BEGINNING")
    dll.insert_at_beginning(5)
    dll.display_forward()

    print("\nFORWARD TRAVERSAL")
    dll.display_forward()

    print("\nBACKWARD TRAVERSAL")
    dll.display_backward()

    print("\nDELETE OPERATION")
    print("Delete 20:", dll.delete(20))
    dll.display_forward()

    print("\nDELETE LAST NODE")
    print("Delete 30:", dll.delete(30))
    dll.display_forward()

    print("\nBACKWARD TRAVERSAL AFTER DELETION")
    dll.display_backward()


if __name__ == "__main__":
    main()
