# uv run python 13_using_dataclasses.py

from dataclasses import dataclass

@dataclass
class Person():
    name:str = None
    city:str = None

    def __post_init__(self):
        # pydantic
        if not isinstance(self.name, str):
            raise Exception("Name must be a string")
        if self.city and self.city not in ["LA", "NY"]:
            raise Exception("Invalid City")


person_a = Person(name="Justin", city="LA")
print(person_a.name, person_a.city)


# class Person():
#     name = None
#     city = None
    
#     def __init__(self, *args, **kwargs):
#         name = kwargs.get("name")
#         if not isinstance(name, str):
#             raise Exception("Name must be a string")
#         self.name = name
#         city = kwargs.get("city")
#         self.city = city


# person_a = Person(name="Justin")
# print(person_a.name)