# uv run python 11_extending_objects.py

class Person():
    name = None

    def get_name(self):
        return self.name


class Customer(Person):
    customer_id = 1


class BestCustomer(Customer):
    def get_name(self):
        return f"{self.name} is your name"

person_a = Customer()
person_a.name = "Justin"


print(isinstance(person_a, BestCustomer))
print(isinstance(person_a, Customer))
print(isinstance(person_a, Person))



if isinstance(person_a, Customer):
    print(person_a.customer_id)
    print(person_a.get_name())
else:
    print("This is not a customer")