
"""
Concept: Singly Linked List

Each node contains:
1. Data
2. Reference to the next node

Operations:
1. Insert at beginning
2. Insert at end
3. Delete a node
4. Search for a value
5. Display the linked list
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def delete(self, data):
        if self.head is None:
            return False

        if self.head.data == data:
            self.head = self.head.next
            return True

        current = self.head

        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return True

            current = current.next

        return False

    def search(self, data):
        current = self.head

        while current:
            if current.data == data:
                return True

            current = current.next

        return False

    def display(self):
        current = self.head

        if current is None:
            print("Linked List is empty")
            return

        while current:
            print(current.data, end="")

            if current.next:
                print(" -> ", end="")

            current = current.next

        print(" -> None")


def main():
    linked_list = SinglyLinkedList()

    print("INSERT AT END")
    linked_list.insert_at_end(10)
    linked_list.insert_at_end(20)
    linked_list.insert_at_end(30)
    linked_list.display()

    print("\nINSERT AT BEGINNING")
    linked_list.insert_at_beginning(5)
    linked_list.display()

    print("\nSEARCH OPERATION")
    print("Search 20:", linked_list.search(20))
    print("Search 50:", linked_list.search(50))

    print("\nDELETE OPERATION")
    print("Delete 20:", linked_list.delete(20))
    linked_list.display()

    print("\nDELETE HEAD NODE")
    print("Delete 5:", linked_list.delete(5))
    linked_list.display()


if __name__ == "__main__":
    main()
