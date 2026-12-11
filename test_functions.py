import unittest
from functions import factorial, is_prime, calculate_grade


class TestFactorial(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_one(self):
        self.assertEqual(factorial(1), 1)

    def test_small_positive(self):
        self.assertEqual(factorial(5), 120)

    def test_large_value(self):
        self.assertEqual(factorial(20), 2432902008176640000)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-3)

    def test_non_integer_raises(self):
        with self.assertRaises(TypeError):
            factorial(4.5)


class TestIsPrime(unittest.TestCase):
    def test_smallest_prime(self):
        self.assertTrue(is_prime(2))

    def test_odd_primes(self):
        for n in (3, 5, 13, 97):
            with self.subTest(n=n):
                self.assertTrue(is_prime(n))

    def test_composites(self):
        for n in (4, 9, 15, 100):
            with self.subTest(n=n):
                self.assertFalse(is_prime(n))

    def test_zero_one_negative(self):
        for n in (0, 1, -7):
            with self.subTest(n=n):
                self.assertFalse(is_prime(n))

    def test_large_prime(self):
        self.assertTrue(is_prime(7919))

    def test_string_raises(self):
        with self.assertRaises(TypeError):
            is_prime("7")


class TestCalculateGrade(unittest.TestCase):
    def test_top_boundary(self):
        self.assertEqual(calculate_grade(100), "A+")
        self.assertEqual(calculate_grade(80), "A+")

    def test_each_band(self):
        cases = {79: "A", 74.5: "A-", 65: "B+", 60: "B", 55: "B-",
                 50: "C+", 45: "C", 40: "D"}
        for marks, grade in cases.items():
            with self.subTest(marks=marks):
                self.assertEqual(calculate_grade(marks), grade)

    def test_fail(self):
        self.assertEqual(calculate_grade(39.99), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_out_of_range(self):
        for marks in (-1, 101):
            with self.subTest(marks=marks):
                with self.assertRaises(ValueError):
                    calculate_grade(marks)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            calculate_grade("ninety")


if __name__ == "__main__":
    unittest.main(verbosity=2)
