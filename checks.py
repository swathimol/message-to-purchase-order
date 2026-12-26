"""Hard checks in plain code. Any flag sends the order to a person."""
PRICES = {"m8 bolt": 4.0, "m8 nut": 1.5, "bearing 6204": 120.0, "hydraulic oil": 310.0}
LIMIT = 50_000

def check(order):
    flags, lines, total = [], [], 0.0
    if not order.supplier: flags.append("missing supplier")
    if not order.delivery_date: flags.append("missing delivery date")
    if not order.items: flags.append("no items")
    if order.multiple_orders: flags.append("multiple orders in one message")
    for i in order.items:
        name = i.name.lower().strip().rstrip("s")
        price = PRICES.get(name)
        if price is None: flags.append(f"unknown item: {i.name}")
        if i.quantity is None or i.quantity <= 0: flags.append(f"bad quantity: {i.name}")
        elif price is not None:
            total += price * i.quantity
            lines.append(f"{i.quantity:g} x {name} @ {price:g}")
        if price is not None and i.unit_price is not None and abs(i.unit_price - price) > 0.01:
            flags.append(f"price mismatch: {name} says {i.unit_price:g}, list {price:g}")
    if total > LIMIT: flags.append("total above approval limit")
    return {"total": total, "reasons": lines, "flags": flags,
            "status": "needs_review" if flags else "awaiting_approval"}
