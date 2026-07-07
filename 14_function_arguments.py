"""
Lesson 14: Function Arguments

Arguments are values you send into a function.
"""

print("Lesson 14: Function Arguments")


def introduce(name, age):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")


introduce("Hina", 19)
introduce(age=25, name="Zain")


def order_drink(size, drink="tea"):
    print(f"{size} {drink}")


order_drink("small")
order_drink("large", "coffee")

# Try it:
# Call introduce with your own name and age.
