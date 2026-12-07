import unittest
 
BOOKING_FEE = 75
 
def ticket_price(age):
    if age < 16:
        price = 550
    elif age >= 65:
        price = 600
    else:
        price = 850
    return price + BOOKING_FEE
 
class TestTicketPrice(unittest.TestCase):
    def test_age_15(self):
        self.assertEqual (ticket_price (15), 625)

    def test_age_16(self):
        self.assertEqual (ticket_price (16), 925)

    def test_age_30(self):
        self.assertEqual (ticket_price (30), 925)

    def test_age_64(self):
        self.assertEqual (ticket_price (64), 925)

    def test_age_65(self):
        self.assertEqual (ticket_price (65), 675)

unittest.main()