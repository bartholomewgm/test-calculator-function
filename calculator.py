def calculator(a, b, operation):
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        return a / b
    else:
        raise ValueError("Unknown operation")


def is_even(num):
    return num % 2 == 0


def safe_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero!")
    return a / b
