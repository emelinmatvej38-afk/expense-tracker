import unittest




def calculate_discount(price, percent):
    return price - (price * percent / 100)


class TestDiscount(unittest.TestCase):
    def test_discount_20(self):
        result = calculate_discount(100,20)
        self.assertEqual(result,80)

    def test_discount_10(self):
        result = calculate_discount(200,10)
        self.assertEqual(result,180)

    def test_discount_0(self):
        result = calculate_discount(100,0)
        self.assertEqual(result,100)

if __name__ == '__main__':
    unittest.main()



