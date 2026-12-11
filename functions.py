"""Source code under test (Lab 04)."""

def factorial(n):
    """Return n! for a non-negative integer n."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n):
    """Return True if n is a prime number, otherwise False."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def calculate_grade(marks):
    """Return the DIU letter grade for marks in the range 0-100."""
    if isinstance(marks, bool) or not isinstance(marks, (int, float)):
        raise TypeError("marks must be a number")
    if marks < 0 or marks > 100:
        raise ValueError("marks must be between 0 and 100")
    scale = [(80, "A+"), (75, "A"), (70, "A-"), (65, "B+"), (60, "B"),
             (55, "B-"), (50, "C+"), (45, "C"), (40, "D")]
    for cutoff, grade in scale:
        if marks >= cutoff:
            return grade
    return "F"
