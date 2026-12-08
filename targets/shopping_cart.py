"""Shopping cart with quantity discounts, a coupon and sales tax (stateful class)."""


class ShoppingCart:
    """Cart of items priced in dollars.

    - add(name, unit_price, qty=1): unit_price > 0 and qty >= 1, else ValueError.
      Adding an existing name increases its quantity (the first price is kept).
    - remove(name, qty=1): lowers the quantity; removes the item at 0.
      KeyError if the item is missing; ValueError if qty < 1 or qty > quantity held.
    - subtotal(): sum of unit_price * qty, where any line with qty >= 10 gets
      10% off that line.
    - apply_coupon(percent): 0 < percent <= 50, else ValueError. One coupon only;
      a second call replaces the first.
    - total(tax_rate=0.07): (subtotal - coupon) * (1 + tax_rate), rounded to cents.
      Orders whose discounted amount is >= 100 get free shipping; otherwise a
      flat 5.99 shipping fee is added before tax.
    """

    SHIPPING_FEE = 5.99
    FREE_SHIPPING_FROM = 100

    def __init__(self):
        self.items = {}
        self.coupon_percent = 0

    def add(self, name: str, unit_price: float, qty: int = 1) -> None:
        if unit_price <= 0 or qty < 1:
            raise ValueError("price must be > 0 and qty >= 1")
        if name in self.items:
            price, held = self.items[name]
            self.items[name] = (price, held + qty)
        else:
            self.items[name] = (unit_price, qty)

    def remove(self, name: str, qty: int = 1) -> None:
        if name not in self.items:
            raise KeyError(name)
        price, held = self.items[name]
        if qty < 1 or qty > held:
            raise ValueError("invalid quantity")
        if qty == held:
            del self.items[name]
        else:
            self.items[name] = (price, held - qty)

    def subtotal(self) -> float:
        total = 0.0
        for price, qty in self.items.values():
            line = price * qty
            if qty >= 10:
                line *= 0.9
            total += line
        return total

    def apply_coupon(self, percent: float) -> None:
        if percent <= 0 or percent > 50:
            raise ValueError("coupon must be in (0, 50]")
        self.coupon_percent = percent

    def total(self, tax_rate: float = 0.07) -> float:
        amount = self.subtotal() * (1 - self.coupon_percent / 100)
        if amount < self.FREE_SHIPPING_FROM:
            amount += self.SHIPPING_FEE
        return round(amount * (1 + tax_rate), 2)
