# uv run python 09_objects.py

name = "Justin"
print(name.upper())
print("Justin".lower())
# str(123) -> "123"
# print()

class Customer():
    # property
    name = "Justin"
    python_year = 2000

    def get_orders(self, *args, **kwargs):
        print("args", args)
        print("kwargs", kwargs)
        print("i am ", self.name)
        # class-based functions = method
        return [1, 2, 3]
    
    def get_python_age(self):
        return 2026 - self.python_year


customer_a = Customer() # instance of the customer class/object
print(customer_a.name)
# print(customer.get("name"))
print(customer_a.get_orders())
print(customer_a.get_python_age())