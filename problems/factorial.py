# two factorial

def factorial(n):
    """
    Calculate the factorial of a non-negative integer n.
    Returns n! (n factorial).
    this program calculates factorial iteratively.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result