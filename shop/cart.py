# Template from myOpenSDET: https://myopensdet.github.io/
"""A tiny shop: work out a cart's total, with coupons and shipping. All amounts are in cents."""

COUPONS = {"SAVE10": 10, "HALF": 50, "WELCOME": 15}  # code -> percent off
FREE_SHIPPING_FROM = 5000  # orders of 50.00 or more ship free
SHIPPING = 499


def subtotal(items: list[dict]) -> int:
    """Add up price x quantity for every line in the cart."""
    return sum(item["price"] * item["qty"] for item in items)


def discount(amount: int, code: str | None) -> int:
    """Return the amount after the coupon. An unknown code is refused."""
    if code is None:
        return amount
    if code not in COUPONS:
        raise ValueError(f"unknown coupon: {code}")
    return amount - amount * COUPONS[code] // 100


def shipping(amount: int) -> int:
    return 0 if amount >= FREE_SHIPPING_FROM else SHIPPING


def total(items: list[dict], code: str | None = None) -> int:
    after = discount(subtotal(items), code)
    return after + shipping(after)
