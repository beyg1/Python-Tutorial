"""
Lesson 9: Chaining Comparisons

Python lets you write range checks in a simple way.
"""

print("Lesson 9: Chaining Comparisons")

score = 85

if 0 <= score <= 100:
    print("This is a valid score.")
else:
    print("This score is not valid.")

if 80 <= score <= 89:
    print("Grade: B")

print()
age = 15

if 13 <= age <= 19:
    print("Teenager")

# Try it:
# Change score to 120. What happens?
