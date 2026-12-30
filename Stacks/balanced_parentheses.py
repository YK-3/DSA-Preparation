
"""
Concept: Balanced Parentheses using Stack

A stack checks whether opening and closing
parentheses are correctly matched.

Supported brackets:
(), {}, []

Time Complexity: O(n)
Space Complexity: O(n)
"""


def is_balanced(expression):
    stack = []

    # Mapping of closing brackets to opening brackets
    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in expression:

        # Push opening brackets
        if char in "({[":
            stack.append(char)

        # Process closing brackets
        elif char in ")}]":

            if not stack:
                return False

            top = stack.pop()

            if top != pairs[char]:
                return False

    # Expression is balanced if stack is empty
    return len(stack) == 0


# Main program
if __name__ == "__main__":

    expressions = [
        "{[()]}",
        "{[(])}",
        "((()))",
        "(()",
        "a + (b * c)"
    ]

    for expression in expressions:

        if is_balanced(expression):
            print(f"{expression} -> Balanced")
        else:
            print(f"{expression} -> Not Balanced")
