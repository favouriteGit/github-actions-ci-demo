import unittest
from app import calculate_total, apply_discount, format_receipt


class TestBusinessCalculations(unittest.TestCase):

    def test_calculate_total(self):
        self.assertEqual(calculate_total(100, 3), 300)

    def test_apply_discount(self):
        self.assertEqual(apply_discount(200, 10), 180)

    def test_format_receipt(self):
        receipt = format_receipt(50, 2, 10)
        self.assertEqual(receipt["subtotal"], 100)
        self.assertEqual(receipt["total"], 90)

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total(-10, 2)

    def test_invalid_discount_is_rejected(self):
        with self.assertRaises(ValueError):
            apply_discount(100, 120)
            
    def test_discount_boundaries(self):
    
        self.assertEqual(apply_discount(100,0), 100)

        self.assertEqual(apply_discount(100,100), 0)

if __name__ == "__main__":
    unittest.main()
