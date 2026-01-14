# uv run python -i 04_total_with_args.py

item_a = 12.50
item_b = 39.99
customer_name = "Justin"

msg = "{name} Thank you for your order. It was {x} dollars total."

def get_total(product_a_price, product_b_price, product_c_price, name="Jusitn"):
    customer_total = product_a_price + product_b_price + product_c_price
    return msg.format(name=name, x=customer_total)