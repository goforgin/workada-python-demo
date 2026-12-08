import pytest
from pricing import calculate_order_total

SAMPLE_ITEMS = [
    {"sku": "KEYBOARD-01", "price": 180.00, "qty": 1},
    {"sku": "MOUSE-02", "price": 20.00, "qty": 1},
]

def test_no_discount():
    assert calculate_order_total(SAMPLE_ITEMS, discount_pct=0.0, tax_rate=0.07) == 214.00

def test_percentage_discount():
    # 10% off $200 = $180, plus 7% tax = $192.60
    assert calculate_order_total(SAMPLE_ITEMS, discount_pct=10.0, tax_rate=0.07) == 192.60

def test_invalid_discount():
    with pytest.raises(ValueError):
        calculate_order_total(SAMPLE_ITEMS, discount_pct=120.0)
