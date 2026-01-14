# uv run python 12_fill_instance_data.py

customer = {
    "id": 1,
    "name": "Justin",
}

my_id = 1
my_name = "Justin"

my_data = dict(my_id = 1, my_name = "Justin")
# print(my_data)

my_other_data = dict(**customer)
# print(my_other_data)



class Person():
    name = None
    city = None

    def __init__(self, *args, **kwargs):
        print(args, kwargs)
        # self.name = name or self.get_fallback()
        for key, value in kwargs.items():
            setattr(self, key, value)



    def get_fallback(self):
        return "Something"


person_a = Person(name="Justin", city="Hawaii")
print(person_a.name, person_a.city)
# print(person_a.get_fallback())

person_b = Person(name="Other")
print(person_b.name)