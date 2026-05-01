import unittest
from calculator import calculator, is_even, safe_divide


class TestCalculator(unittest.TestCase):

    # Задача 1
    def test_add(self):
        self.assertEqual(calculator(2, 3, 'add'), 5)

    def test_subtract(self):
        self.assertEqual(calculator(5, 3, 'subtract'), 2)

    def test_multiply(self):
        self.assertEqual(calculator(4, 3, 'multiply'), 12)

    def test_divide(self):
        self.assertEqual(calculator(10, 2, 'divide'), 5)

    # Задача 2 (параметрические тесты через subTest)

    def test_is_even(self):
        test_cases = [
            (2, True),
            (3, False),
            (0, True),
            (-2, True),
            (-3, False)
        ]

        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(is_even(num), expected)

    # Задача 3

    def test_safe_divide(self):
        self.assertEqual(safe_divide(10, 2), 5)

    def test_safe_divide_zero(self):
        with self.assertRaises(ZeroDivisionError):
            safe_divide(10, 0)


if __name__ == '__main__':
    unittest.main()
