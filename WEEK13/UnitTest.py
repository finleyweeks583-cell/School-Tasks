import unittest
 
def discount(total):
    if total >= 50:
        return 5
    else:
        return 0
 
class TestDiscount(unittest.TestCase):
    def test_big_order(self):
        self.assertEqual(discount(60), 5)
 
    def test_exactly_fifty(self):
        self.assertEqual(discount(50), 5)
 
    def test_just_under(self):
        self.assertEqual(discount(49), 0)
 
unittest.main()
