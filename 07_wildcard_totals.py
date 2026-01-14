# uv run python 07_wildcard_totals.py

msg = "{name} Thank you for your order. It was {x} dollars total."


def check_is_number(my_str):
    return f"{my_str}".isnumeric()

def get_total(*product_prices, name="Jusitn", **kwargs):
    totals = 0
    for price in product_prices:
        if check_is_number(price):
            # new_val = old_val + price
            # new_val += price
            # totals = totals + price
            totals +=  price
    print(name, totals)
    customer_total = totals
    last_name = kwargs.get("last_name")
    if last_name:
        name = f"{name} {last_name}"
    return msg.format(name=name, x=customer_total)


final_msg = get_total(1, 2, 3, 1, 1, 2, "asdf", name="Justin",)
print(final_msg)

final_msg = get_total(1, 2, 3, 1, 1, 2, "asdf", name="Justin", last_name="Mitchel")
print(final_msg)