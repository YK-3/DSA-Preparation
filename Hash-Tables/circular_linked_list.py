
"""
Concept: Circular Linked List

The last node points back to the head node.

Operations:
1. Insert at beginning
2. Insert at end
3. Delete a node
4. Search for a value
5. Display the circular linked list
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node
            return

        new_node.next = self.head
        self.head = new_node
        self.tail.next = self.head

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node
            return

        self.tail.next = new_node
        self.tail = new_node
        self.tail.next = self.head

    def delete(self, data):
        if self.head is None:
            return False

        current = self.head
        previous = self.tail

        while True:
            if current.data == data:

                # Only one node exists.
                if current == self.head and current == self.tail:
                    self.head = self.tail = None

                elif current == self.head:
                    self.head = current.next
                    self.tail.next = self.head

                elif current == self.tail:
                    self.tail = previous
                    self.tail.next = self.head

                else:
                    previous.next = current.next

                return True

            previous = current
            current = current.next

            if current == self.head:
                break

        return False

    def search(self, data):
        if self.head is None:
            return False

        current = self.head

        while True:
            if current.data == data:
                return True

            current = current.next

            if current == self.head:
                break

        return False

    def display(self):
        if self.head is None:
            print("Circular Linked List is empty")
            return

        current = self.head

        while True:
            print(current.data, end=" -> ")
            current = current.next

            if current == self.head:
                break

        print("(Back to Head)")


def main():
    cll = CircularLinkedList()

    print("INSERT AT END")
    cll.insert_at_end(10)
    cll.insert_at_end(20)
    cll.insert_at_end(30)
    cll.display()

    print("\nINSERT AT BEGINNING")
    cll.insert_at_beginning(5)
    cll.display()

    print("\nSEARCH OPERATION")
    print("Search 20:", cll.search(20))
    print("Search 50:", cll.search(50))

    print("\nDELETE OPERATION")
    print("Delete 20:", cll.delete(20))
    cll.display()

    print("\nDELETE HEAD NODE")
    print("Delete 5:", cll.delete(5))
    cll.display()

    print("\nDELETE LAST NODE")
    print("Delete 30:", cll.delete(30))
    cll.display()


if __name__ == "__main__":
    main()
