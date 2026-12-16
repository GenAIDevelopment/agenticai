import unittest

from calc import add, subtract, multiply, divide, modulus


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(multiply(10, 5), 50)

    def test_divide(self):
        self.assertEqual(divide(10, 5), 2)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)


if __name__ == "__main__":
    unittest.main()