import unittest

from shop import bill


class BillTest(unittest.TestCase):
    def test_empty_cart(self):
        self.assertEqual(bill({}), 0)

    def test_two_flowers(self):
        self.assertEqual(bill({"rose": 3, "lily": 1}), 195)

    def test_delivery_fee(self):
        self.assertEqual(bill({"rose": 3}, delivery=True), 175)

    def test_no_fee_for_big_orders(self):
        self.assertEqual(bill({"lily": 10}, delivery=True), 600)

    def test_no_fee_from_exactly_500(self):
        self.assertEqual(bill({"lily": 6, "jasmine": 4}, delivery=True), 500)


if __name__ == "__main__":
    unittest.main()
