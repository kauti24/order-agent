from tools.tools import get_order, order_total


def test_get_order():
    assert get_order("101")["status"] == "Shipped"


def test_missing_order():
    assert "error" in get_order("999")


def test_order_total():
    assert order_total(1500, 2) == {"total": 3000}