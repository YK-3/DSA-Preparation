
"""
Concept: Stack - LIFO Principle

LIFO means Last In, First Out.

Operations:
1. Push - Insert an element.
2. Pop - Remove the top element.
3. Peek - View the top element.
4. is_empty - Check whether the stack is empty.
5. Display - Show stack elements.

Time Complexity:
Push: O(1) amortized
Pop: O(1)
Peek: O(1)
Display: O(n)

Space Complexity: O(n)
"""


class Stack:
    def __init__(self):
        self.items = []

    # Insert an element onto the stack
    def push(self, value):
        self.items.append(value)
        print(f"Pushed: {value}")

    # Remove the top element
    def pop(self):
        if self.is_empty():
            print("Stack is empty!")
            return None

        value = self.items.pop()
        print(f"Popped: {value}")
        return value

    # View the top element
    def peek(self):
        if self.is_empty():
            print("Stack is empty!")
            return None

        return self.items[-1]

    # Check whether stack is empty
    def is_empty(self):
        return len(self.items) == 0

    # Display stack elements
    def display(self):
        if self.is_empty():
            print("Stack is empty!")
        else:
            print("Stack (bottom to top):", self.items)


# Main program
if __name__ == "__main__":
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    stack.display()

    print("Top element:", stack.peek())

    stack.pop()

    stack.display()

    print("Is stack empty?", stack.is_empty())
