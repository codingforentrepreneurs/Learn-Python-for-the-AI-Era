# uv run python 05_looping.py.py

name = "Justin"
print(len(name))


iterations = 0
for x_letter in name:
    iterations = iterations + 1
    print(x_letter.upper())
print(iterations)
print(iterations == len(name))



names = ["Justin", "Mitchel", "Jon", "Snow"]

iterations = 0
for x_letter in names:
    iterations = iterations + 1
    print("hey there {name}".format(name=x_letter))
