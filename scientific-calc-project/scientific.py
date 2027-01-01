import math


class ScientificCalculator:

    def sin(self, x):
        return math.sin(math.radians(x))

    def cos(self, x):
        return math.cos(math.radians(x))

    def tan(self, x):
        return math.tan(math.radians(x))

    def cot(self, x):
        if math.isclose(math.tan(math.radians(x)), 0, abs_tol=1e-12):
            raise ValueError("cotangent is undefined for this angle")
        return 1 / math.tan(math.radians(x))

    def sec(self, x):
        if math.isclose(math.cos(math.radians(x)), 0, abs_tol=1e-12):
            raise ValueError("Secant is undefined for this angle")
        return 1 / math.cos(math.radians(x))

    def csc(self, x):
        if math.isclose(math.sin(math.radians(x)), 0, abs_tol=1e-12):
            raise ValueError("Cosecant is undefined for this angle")
        return 1 / math.sin(math.radians(x))

    def sqrt(self, x):
        if x < 0:
            raise ValueError("Square root of negative number is not allowed")
        return math.sqrt(x)

    def log(self, x):
        if x <= 0:
            raise ValueError("logarithm is only defined for positive numbers")
        return math.log10(x)

    def ln(self, x):
        if x<= 0:
            raise ValueError("Natural logarithm is only defined for positive numbers")
        return math.log(x)

    def factorial(self, x):
        if x < 0 or not float(x).is_integer():
            raise ValueError("Factorial is only defined for non-negative integers")
        return math.factorial(int(x))
