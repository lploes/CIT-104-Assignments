"""
File: binomial_sqrt.py
Finds a square root using the binomial series. It does not use math.sqrt,
pow, or **. It only uses +, -, *, / and loops.

The binomial series for a square root is:

    sqrt(1 + x) = 1 + x/2 - x^2/8 + x^3/16 - 5x^4/128 + ...

It only works when x is between -1 and 1, and it works fastest when x is
close to 0. So the function first scales n to a number close to 1, uses the
series on that number, and then scales the answer back.
"""

# Stop adding terms when the next term is this small. It is too small to
# change the answer, so the result is accurate to about 15 digits.
TOLERANCE = 1e-16


def binomial_sqrt(n):
    """Returns the square root of n (n must be 0 or greater)."""
    # Step 1: handle the inputs that cannot be done with the series
    if n != n:
        # Only "not a number" is not equal to itself
        raise ValueError("Input must be a number.")
    if n < 0:
        raise ValueError("Cannot take the square root of a negative number.")
    if n == 0:
        return 0.0
    if n == n * 2:
        # Only infinity stays the same when it is doubled (n is not 0 here)
        raise ValueError("Input must be a finite number.")

    # Step 2: scale n into the range 0.4 up to (but not including) 1.6.
    # Dividing n by 4 divides its square root by 2, because sqrt(4) = 2.
    # So scale keeps track of what to multiply the final answer by.
    m = n * 1.0
    scale = 1.0
    while m >= 1.6:
        m = m / 4
        scale = scale * 2
    while m < 0.4:
        m = m * 4
        scale = scale / 2

    # Step 3: add up the series for sqrt(1 + x), where 1 + x = m.
    # Now x is between -0.6 and 0.6, so every term is smaller than the last.
    x = m - 1
    total = 1.0         # the first term of the series
    term = 1.0
    k = 0
    size = 1.0
    while size >= TOLERANCE:
        k = k + 1
        # Each term is the one before it times (0.5 - (k - 1)) / k times x
        term = term * (0.5 - (k - 1)) / k * x
        total = total + term
        # size is the term without its sign (no abs function needed)
        size = term
        if size < 0:
            size = -size

    # Step 4: scale the answer back up or down
    return total * scale