
"""
Concept: Min Stack

A Min Stack supports retrieving the minimum element
in constant time O(1).

Operations:
1. Push
2. Pop
3. Peek
4. Get Minimum

Time Complexity:
Push: O(1)
Pop: O(1)
Peek: O(1)
Get Minimum: O(1)

Space Complexity: O(n)
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    # Insert an element
    def push(self, value):
        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

        print(f"Pushed: {value}")

    # Remove the top element
    def pop(self):
        if not self.stack:
            print("Stack is empty!")
            return None

        value = self.stack.pop()

        if value == self.min_stack[-1]:
            self.min_stack.pop()

        print(f"Popped: {value}")
        return value

    # View the top element
    def peek(self):
        if not self.stack:
            print("Stack is empty!")
            return None

        return self.stack[-1]

    # Retrieve the minimum element
    def get_min(self):
        if not self.min_stack:
            print("Stack is empty!")
            return None

        return self.min_stack[-1]

    # Display stack
    def display(self):
        print("Stack:", self.stack)


# Main program
if __name__ == "__main__":

    stack = MinStack()

    stack.push(5)
    stack.push(3)
    stack.push(7)
    stack.push(2)

    stack.display()

    print("Top element:", stack.peek())
    print("Minimum element:", stack.get_min())

    stack.pop()

    print("Minimum after pop:", stack.get_min())

    stack.pop()

    print("Minimum after another pop:", stack.get_min())

    stack.display()
