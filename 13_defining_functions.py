"""
Lesson 13: Defining Functions

A function is a reusable block of code.
Define it once, then call it whenever you need it.
"""

print("Lesson 13: Defining Functions")


def greet():
    print("Hello!")


greet()
greet()


def greet_person(name):
    print(f"Hello, {name}!")


greet_person("Mina")
greet_person("Omar")


def add(a, b):
    return a + b


result = add(3, 4)
print(result)

# Try it:
# Create a function called say_bye that prints "Goodbye!".
