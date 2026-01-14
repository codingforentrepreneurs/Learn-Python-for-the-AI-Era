def my_function(name=None):
    label = "World"
    if name:
        label = f"{name}"
    return {"Hello": label}