import unittest
from calculator import add, subtract, multiply, divide
import math

class TestCalculator(unittest.TestCase):
    # Test addition
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    # Test subtraction
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(10, -2), 12)

    # Test multiplication
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 5), -10)

    # Test division
    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(9, 3), 3)

    # Test division by zero
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

     # --- Invalid Input Tests ---
    def test_string_input(self):
        with self.assertRaises(TypeError):
            add("2", 3)
        with self.assertRaises(TypeError):
            multiply(4, "x")

    def test_nan_input(self):
        with self.assertRaises(ValueError):
            add(math.nan, 5)
        with self.assertRaises(ValueError):
            subtract(10, math.nan)

if __name__ == '__main__':
    unittest.main()