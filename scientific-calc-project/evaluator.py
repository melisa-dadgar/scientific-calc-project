from scientific import ScientificCalculator
from stack import ArrayStack


def evaluate_postfix(tokens):
    calculator = ScientificCalculator()
    stack = ArrayStack()

    functions = ('sin', 'cos', 'tan', 'cot', 'sec', 'csc', 'sqrt', 'log', 'ln')

    for token in tokens:
        if token in functions:
            if len(stack) < 1:
                raise ValueError("Invalid expression")

            x = stack.pop()
            result = getattr(calculator, token)(x)
            stack.push(result)

        elif token not in ('+', '-', '*', '/', '^'):
            stack.push(float(token))
        else:
            if len(stack) < 2:
                raise ValueError("Invalid postfix expression")

            right = stack.pop()
            left = stack.pop()

            if token == '+':
                result = left + right
            elif token == '-':
                result = left - right
            elif token == '*':
                result = left * right
            elif token == '/':
                if right == 0:
                    raise ZeroDivisionError("Cannot divide by zero")
                result = left / right
            elif token == '^':
                result = left ** right

            stack.push(result)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression")

    return stack.pop()
