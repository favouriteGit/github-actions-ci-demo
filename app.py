def calculate_total(price, quantity):
    """Calculate the total cost of items."""
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative.")
    return price * quantity


def apply_discount(total, discount_percent):
    """Apply a percentage discount to a total."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100.")
    return total * (1 - discount_percent / 100)


def format_receipt(price, quantity, discount_percent=0):
    """Generate a simple receipt summary."""
    subtotal = calculate_total(price, quantity)
    final_total = apply_discount(subtotal, discount_percent)
    return {
        "subtotal": round(subtotal, 2),
        "discount": discount_percent,
        "total": round(final_total, 2),
    }
