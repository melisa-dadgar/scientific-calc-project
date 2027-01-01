# turning infix to postfix
from stack import ArrayStack
from tokenizer import tokenize, validate_tokens


def precedence(op):
    if op in ('+', '-'):
        return 1
    elif op in ('*', '/'):
        return 2
    elif op == '^':
        return 3
    elif op in ('sin', 'cos', 'tan', 'cot', 'sec', 'csc', 'sqrt', 'log', 'ln'):
        return 4


def infix_to_postfix(tokens):
    stack = ArrayStack()
    output = []
    operators = ('+', '-', '*', '/', '^')
    functions = ('sin', 'cos', 'tan', 'cot',
                 'sec', 'csc', 'sqrt', 'log', 'ln')

    for token in tokens:
        if token not in operators and token not in functions and token not in ('(', ')'):
            output.append(token)
        elif token == '(':
            stack.push(token)
        elif token == ')':
            while not stack.is_empty() and stack.top() != '(':
                output.append(stack.pop())
            if stack.is_empty():
                raise ValueError("Mismatched parentheses")
            stack.pop()
            if not stack.is_empty() and stack.top() in functions:
                output.append(stack.pop())
        elif token in functions:
            stack.push(token)
        else:
            while not stack.is_empty() and stack.top() != '(':
                top = stack.top()
                if precedence(top) > precedence(token):
                    output.append(stack.pop())
                elif precedence(top) == precedence(token) and token != '^':
                    output.append(stack.pop())
                else:
                    break
            stack.push(token)

    while not stack.is_empty():
        if stack.top() == '(':
            raise ValueError("Mismatched parentheses")
        output.append(stack.pop())
    return output


def parse_expression(expression):
    tokens = tokenize(expression)
    validate_tokens(tokens)
    return infix_to_postfix(tokens)
