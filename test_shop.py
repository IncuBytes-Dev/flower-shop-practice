import unittest

from shop import bill


class BillTest(unittest.TestCase):
    def test_empty_cart(self):
        self.assertEqual(bill({}), 0)

    def test_two_flowers(self):
        self.assertEqual(bill({"rose": 3, "lily": 1}), 195)


if __name__ == "__main__":
    unittest.main()
