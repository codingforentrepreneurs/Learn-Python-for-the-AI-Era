# uv run python 06_conditions.py

show_name = False
show_other_name = 0

if show_name:
    print("Justin Mitchel")
elif f"{show_name}".lower() == "false":
    print("this is going to always print when false")
else:
    print("no show of name")

my_number = 4
is_even = my_number % 2 == 0
is_odd = not is_even

if is_even:
    print("my number is even")

if is_odd:
    print(f"{my_number} is odd")

if show_other_name:
    print("other name")

True
False
1
0
"TRUE".lower() == "true".lower() # True