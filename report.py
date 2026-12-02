def order_total(quantity, unit_price):
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    return quantity * unit_price


print(order_total(3, 50))
