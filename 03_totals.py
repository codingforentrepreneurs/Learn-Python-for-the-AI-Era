# uv run python -i 03_totals.py

item_a = 12.50
item_b = 39.99
customer_name = "Justin"

msg = "{name} Thank you for your order. It was {x} dollars total."

def get_total():
    customer_total = item_a + item_b
    return msg.format(name=customer_name, x=customer_total)