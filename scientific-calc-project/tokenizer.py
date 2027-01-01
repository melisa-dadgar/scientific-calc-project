def tokenize(expression):
    tokens = []
    number = ""
    word = ""

    for char in expression:
        if char.isdigit() or char == '.':
            if word:
                tokens.append(word)
                word = ""
            number += char
        elif char.isalpha():
            if number:
                tokens.append(number)
                number = ""
            word += char

        else:
            if number:
                tokens.append(number)
                number = ""

            if word:
                tokens.append(word)
                word = ""

            if char in "+-*/^()":
                tokens.append(char)

    if number:
        tokens.append(number)

    if word:
        tokens.append(word)

    return tokens


def validate_tokens(tokens):
    operators = ('+', '-', '*', '/', '^')
    functions = ('sin', 'cos', 'tan', 'cot',
                 'sec', 'csc', 'sqrt', 'log', 'ln')
    previous = None
    balance = 0

    for token in tokens:
        if token in operators and previous in operators:
            raise ValueError("Two operators cannot be consecutive")
        if token.isalpha() and token not in functions:
            raise ValueError("Unknown function")
        previous = token

        if token == '(':
            balance += 1
        elif token == ')':
            balance -= 1
    if balance != 0:
        raise ValueError("Mismatched parentheses")

    return True
