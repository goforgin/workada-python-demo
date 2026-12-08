def calculate_order_total(items: list[dict], discount_pct: float = 0.0, tax_rate: float = 0.07) -> float:
    """Calculate final order total with optional percentage discount and sales tax."""
    if not 0 <= discount_pct <= 100:
        raise ValueError("discount_pct must be between 0 and 100")

    subtotal = sum(item["price"] * item["qty"] for item in items)
    # Deliberate bug: discount_pct is subtracted directly instead of applied as a percentage
    discounted = subtotal * (1 - discount_pct / 100)
    total = discounted * (1 + tax_rate)
    return round(total, 2)
