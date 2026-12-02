"""
File: test_binomial_sqrt.py
Tests binomial_sqrt. The built-in math.sqrt is only used here to check
the answers, never inside binomial_sqrt itself.
"""

import math
from binomial_sqrt import binomial_sqrt

ALLOWED_ERROR = 1e-10

# The required inputs plus four of my own
required = [0, 1, 2, 0.5, 10, 1000000]
my_own = [144, 0.0001, 1.9999999, 123456789]


def test_value(n):
    """Tests one input and returns True if it passed."""
    answer = binomial_sqrt(n)
    correct = math.sqrt(n)
    error = answer - correct
    if error < 0:
        error = -error
    passed = error <= ALLOWED_ERROR
    if passed:
        result = "PASS"
    else:
        result = "FAIL"
    print(f"{result}  n = {n}  answer = {answer!r}  "
          f"math.sqrt = {correct!r}  error = {error:.2e}")
    return passed


def test_negative(n):
    """Tests that a negative input raises a ValueError."""
    try:
        binomial_sqrt(n)
    except ValueError as message:
        print(f"PASS  n = {n}  raised ValueError: {message}")
        return True
    print(f"FAIL  n = {n}  no error was raised")
    return False


def main():
    results = []
    print("Required inputs")
    for n in required:
        results.append(test_value(n))
    results.append(test_negative(-4))
    print("\nMy own inputs")
    for n in my_own:
        results.append(test_value(n))

    print(f"\n{results.count(True)} of {len(results)} tests passed")


main()