
from parser import parse_expression
from evaluator import evaluate_postfix

tests = [
    # Basic operations
    "10 + 5",
    "20 - 8",
    "6 * 7",
    "20 / 4",
    "2 ^ 3",

    # Precedence and parentheses
    "12 + 3 * (5 - 2)",
    "2 ^ 3 ^ 2",
    "((2 + 3) * 4)",

    # Scientific functions
    "sin(30)",
    "cos(60)",
    "tan(45)",
    "cot(45)",
    "sec(60)",
    "csc(30)",
    "sqrt(25)",
    "log(100)",
    "ln(1)",

    # Combined expressions
    "sin(30) + sqrt(25)",
    "log(100) * cos(60)",
    "sqrt(16) + 2 ^ 3",
    "sin(30) * cos(60) + 2",
    "sin(sqrt(900))",
]

print("========== VALID EXPRESSIONS ==========")

for expression in tests:
    try:
        postfix = parse_expression(expression)
        result = evaluate_postfix(postfix)

        print(f"Expression: {expression}")
        print(f"Postfix: {postfix}")
        print(f"Result: {result}")

    except Exception as e:
        print(f"Expression: {expression}")
        print(f"ERROR: {type(e).__name__}: {e}")

    print("-" * 40)


print("\n========== ERROR HANDLING ==========")

error_tests = [
    "10 / 0",
    "log(0)",
    "sqrt(0 - 4)",
    "sin(30",
    "10 + * 5",
    "5 / (2 - 2)",
    "unknown(5)",
]

for expression in error_tests:
    try:
        result = evaluate_postfix(parse_expression(expression))
        print(f"{expression} = {result}")

    except Exception as e:
        print(f"{expression} -> {type(e).__name__}: {e}")

    print("-" * 40)
