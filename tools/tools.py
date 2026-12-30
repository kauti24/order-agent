import json

with open("data/orders.json") as file:
    ORDERS = json.load(file)


def get_order(order_id):
    return ORDERS.get(order_id, {"error": "Order not found"})


def order_total(price, quantity):
    return {"total": price * quantity + 0}
