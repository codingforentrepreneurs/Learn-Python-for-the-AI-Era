# uv run python 10_setters_getters.py.py


class Person():
    name = None

    def set_name(self, new_name):
        self.name = new_name
        return self.name
    
    def get_name(self):
        return self.name


justin = Person()
# justin.set_name("Justin asdfs")
print(justin.get_name())
# justin.name = "This"