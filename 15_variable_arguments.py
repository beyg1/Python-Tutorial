"""
Lesson 15: Variable Arguments

Use *args when a function should accept any number of values.
The values are collected into a tuple.
"""

print("Lesson 15: Variable Arguments")


def add_all(*numbers):
    total = 0

    for number in numbers:
        total = total + number

    return total


print(add_all(1, 2))
print(add_all(1, 2, 3, 4))
print(add_all(10))


def show_names(*names):
    for name in names:
        print(f"Hello, {name}!")


show_names("Ali", "Sara", "Mina")

# Try it:
# Call add_all with five numbers.
