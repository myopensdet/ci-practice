# Template from myOpenSDET: https://myopensdet.github.io/
import pytest

from shop.cart import discount, shipping, subtotal, total

BOOK = {"sku": "SNS-0042", "price": 2499, "qty": 1}
PEN = {"sku": "SNS-0007", "price": 150, "qty": 4}


def test_subtotal_adds_every_line():
    assert subtotal([BOOK, PEN]) == 2499 + 600


def test_coupon_takes_ten_percent_off():
    assert discount(3000, "SAVE10") == 2700


def test_unknown_coupon_is_refused():
    with pytest.raises(ValueError, match="unknown coupon"):
        discount(3000, "FREE100")


@pytest.mark.parametrize(("amount", "fee"), [(4999, 499), (5000, 0), (5001, 0)])
def test_shipping_is_free_from_fifty(amount, fee):
    assert shipping(amount) == fee


def test_total_with_coupon_and_shipping():
    # 2 books = 49.98, minus 10% (4.99, the discount is rounded down) = 44.99, plus 4.99 shipping
    assert total([{**BOOK, "qty": 2}], "SAVE10") == 4499 + 499
