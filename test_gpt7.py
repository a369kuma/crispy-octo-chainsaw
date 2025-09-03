import unittest
from gpt7 import Product, Cart, PercentageDiscount, FixedAmountDiscount, StandardShipping, ExpressShipping, FreeShipping, CreditCardProcessor, PayPalProcessor

class TestCart(unittest.TestCase):
    def setUp(self):
        self.product1 = Product("Laptop", 1000.00, 2.5)
        self.product2 = Product("Phone", 500.00, 1.0)
        self.product3 = Product("Table", 200.00, 15.0)

    def test_empty_cart(self):
        cart = Cart(None, None)
        self.assertEqual(cart.subtotal(), 0.0)
        self.assertEqual(cart.total_weight(), 0.0)
        self.assertEqual(cart.final_total(), 0.0)

    def test_subtotal_and_weight(self):
        cart = Cart(None, None)
        cart.add_item(self.product1)
        cart.add_item(self.product2)
        self.assertEqual(cart.subtotal(), 1500.00)
        self.assertEqual(cart.total_weight(), 3.5)

    def test_percentage_discount(self):
        cart = Cart(PercentageDiscount(10), None)
        cart.add_item(self.product1)
        self.assertEqual(cart.final_total(), 900.00)

    def test_fixed_amount_discount(self):
        cart = Cart(FixedAmountDiscount(100), None)
        cart.add_item(self.product1)
        self.assertEqual(cart.final_total(), 900.00)

    def test_standard_shipping(self):
        cart = Cart(None, StandardShipping(0))
        cart.add_item(self.product3)
        self.assertEqual(cart.final_total(), 225.00)

    def test_express_shipping(self):
        cart = Cart(None, ExpressShipping(0))
        cart.add_item(self.product3)
        self.assertEqual(cart.final_total(), 250.00)

    def test_free_shipping(self):
        cart = Cart(None, FreeShipping())
        cart.add_item(self.product3)
        self.assertEqual(cart.final_total(), 200.00)

    def test_combined_discount_and_shipping(self):
        cart = Cart(PercentageDiscount(10), StandardShipping(0))
        cart.add_item(self.product1)
        cart.add_item(self.product2)
        self.assertEqual(cart.final_total(), 1365.00)

    def test_credit_card_payment(self):
        processor = CreditCardProcessor(1500.00)
        processor.pay(1500.00)

    def test_paypal_payment(self):
        processor = PayPalProcessor(1500.00)
        processor.pay(1500.00)

if __name__ == "__main__":
    unittest.main()
