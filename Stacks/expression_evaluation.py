
"""
Concept: Expression Evaluation using Stack

Expression Types:
1. Infix:   10 + 5
2. Postfix: 10 5 +
3. Prefix:  + 10 5

Supported operators: +, -, *, /

Time Complexity:
Infix Evaluation: O(n)
Postfix Evaluation: O(n)
Prefix Evaluation: O(n)

Space Complexity: O(n)
"""


# Apply an arithmetic operator
def apply_operator(a, b, operator):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        return a / b


# Evaluate postfix expression
def evaluate_postfix(expression):
    stack = []

    for token in expression.split():

        if token not in "+-*/":
            stack.append(float(token))

        else:
            b = stack.pop()
            a = stack.pop()

            result = apply_operator(a, b, token)
            stack.append(result)

    return stack.pop()


# Evaluate prefix expression
def evaluate_prefix(expression):
    stack = []

    tokens = expression.split()

    for token in reversed(tokens):

        if token not in "+-*/":
            stack.append(float(token))

        else:
            a = stack.pop()
            b = stack.pop()

            result = apply_operator(a, b, token)
            stack.append(result)

    return stack.pop()


# Convert infix expression to postfix
def infix_to_postfix(expression):
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2
    }

    stack = []
    output = []

    tokens = expression.split()

    for token in tokens:

        if token not in "+-*/()":
            output.append(token)

        elif token == '(':
            stack.append(token)

        elif token == ')':

            while stack and stack[-1] != '(':
                output.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses")

            stack.pop()

        else:

            while (
                stack
                and stack[-1] != '('
                and precedence[stack[-1]] >= precedence[token]
            ):
                output.append(stack.pop())

            stack.append(token)

    while stack:

        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses")

        output.append(stack.pop())

    return " ".join(output)


# Main program
if __name__ == "__main__":

    infix = "10 + 5 * 2"
    postfix = "10 5 2 * +"
    prefix = "+ 10 * 5 2"

    print("Infix Expression:", infix)
    print("Postfix Expression:", infix_to_postfix(infix))
    print("Postfix Evaluation:", evaluate_postfix(postfix))

    print("\nPrefix Expression:", prefix)
    print("Prefix Evaluation:", evaluate_prefix(prefix))

    print("\nInfix Evaluation:",
          evaluate_postfix(infix_to_postfix(infix)))
