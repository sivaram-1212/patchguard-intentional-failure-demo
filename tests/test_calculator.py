import unittest

from app.calculator import add


class CalculatorTests(unittest.TestCase):
    def test_add_two_numbers(self) -> None:
        self.assertEqual(add(2, 2), 4)


if __name__ == "__main__":
    unittest.main()
