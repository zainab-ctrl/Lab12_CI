import unittest
from calculator import addition, subtraction, multiplication


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(addition(10, 5), 15)

    def test_subtraction(self):
        self.assertEqual(subtraction(10, 5), 5)

    def test_multiplication(self):
        self.assertEqual(multiplication(10, 5), 50)


if __name__ == '__main__':
    unittest.main()
