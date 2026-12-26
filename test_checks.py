from checks import check
from extract import Order, Item

def order(**kw):
    base = dict(is_order=True, supplier="A", delivery_date="5 Jan", items=[Item(name="m8 bolt", quantity=10)])
    return Order(**{**base, **kw})

def test_clean():
    assert check(order())["status"] == "awaiting_approval"

def test_missing_supplier():
    assert check(order(supplier=None))["status"] == "needs_review"

def test_limit():
    assert check(order(items=[Item(name="bearing 6204", quantity=900)]))["flags"]
