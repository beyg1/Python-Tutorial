"""
Lesson 11: Iterables

An iterable is something Python can loop over.
Strings, lists, and range objects are common iterables.
"""

print("Lesson 11: Iterables")

name = "Ali"
for letter in name:
    print(letter)

print()
colors = ["red", "green", "blue"]
for color in colors:
    print(color)

print()
for number in range(3):
    print(number)

print()
print("green" in colors)
print("yellow" in colors)

# Try it:
# Make your own list of three hobbies and loop over it.
