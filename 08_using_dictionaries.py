# uv run python 08_using_dictionaries.py

name = "Justin"
order = ["product_a", "product_b"]
products = ["product_a", "product_b", "product_c"]
products_prices = [15, 20, 40]



# -> csv, json, SQL, Redis
customer = {
    "id": 1,
    "name": "Justin",
    "address": {
        "street": "1233 asdfhasd"
    }
}

items = {
    "product_a": {
        "label": "Product A",
        "price": 15
    },
    "product_b": {
        "label": "Product B",
        "price":40
    },
    "product_c": {
        "label": "Product C",
        "price": 39
    }
}

order_total = 0
for order_item in order:
    product_object = items[order_item]
    order_total += product_object.get("price")

print(order_total, "for", customer.get("name"))



# for index, product in enumerate(products):
#     print(index, product, products_prices[index])
#     for order_product in order:
#         if product == order_product:
#             order_total += products_prices[index]

# print(f"users' order is {order_total}")