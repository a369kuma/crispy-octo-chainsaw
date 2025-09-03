from typing import List, Dict, Any
import math

class Product:
    def __init__(self, name: str, price: float, weight: float):
        self.name = name
        self.price = price
        self.weight = weight

    def __repr__(self):
        return f"{self.name} (Price: {self.price}, Weight: {self.weight})"

class Cart:
    def __init__(self, discount_strategy, shipping_strategy):
        self.products: List[Product] = []
        self.discount_strategy = discount_strategy
        self.shipping_strategy = shipping_strategy

    def add_item(self, product: Product):
        self.products.append(product)

    def subtotal(self) -> float:
        return round(sum(p.price for p in self.products), 2)

    def total_weight(self) -> float:
        return round(sum(p.weight for p in self.products), 2)

    def set_discount_strategy(self, strategy):
        self.discount_strategy = strategy

    def set_shipping_strategy(self, strategy):
        self.shipping_strategy = strategy

    def final_total(self) -> float:
        subtotal = self.subtotal()

        if self.discount_strategy:
            subtotal = self.discount_strategy.apply(subtotal)

        if self.shipping_strategy:
            shipping_cost = self.shipping_strategy.calculate(self.total_weight())
            subtotal += shipping_cost

        return round(subtotal, 2)

class DiscountStrategy:
    def __init__(self, price: float):
        self.price = price
        
    def apply(self, price: float):
        raise NotImplementedError  # Fixed exception name

class PercentageDiscount:
    def __init__(self, percentage: float):
        self.percentage = percentage

    def apply(self, price: float):
        discount = price * (self.percentage/100)
        return round(price - discount, 2)

class FixedAmountDiscount:
    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, price: float):
        return round(price - self.amount, 2)

class ShippingStrategy:
    def calculate(self, weight: float):
        raise NotImplementedError  # Fixed exception name

class StandardShipping(ShippingStrategy):
    def calculate(self, weight: float):
        if weight <= 5:
            return 5.00
        elif weight <= 20:
            return 10.00
        else:
            return 25.00

class ExpressShipping(ShippingStrategy):
    def calculate(self, weight: float):
        if weight <= 5:
            return 15.00
        elif weight <= 20:
            return 25.00
        else:
            return 50.00

class FreeShipping:
    def calculate(self, weight: float):
        return 0.00


class PaymentProcessor:
    def __init__(self, amount: float):
        self.amount = amount

    def pay(self, amount: float):
        raise NotImplementedError

class CreditCardProcessor(PaymentProcessor):
    def pay(self, amount: float):
        if amount != self.amount:
            raise ValueError("Payment amount does not match the initialized amount.")
        print(f"Paid {self.amount} using Credit Card")

class PayPalProcessor(PaymentProcessor):
    def pay(self, amount: float):
        if amount != self.amount:
            raise ValueError("Payment amount does not match the initialized amount.")
        print(f"Paid {self.amount} using PayPal")

