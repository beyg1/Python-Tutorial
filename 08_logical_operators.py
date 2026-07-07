"""
Lesson 8: Logical Operators

Logical operators combine conditions:
- and: both must be True
- or: at least one must be True
- not: reverses True and False
"""

print("Lesson 8: Logical Operators")

age = 34
has_id = True

if age >= 18 and has_id:
    print("You may enter.")
else:
    print("You may not enter.")

print()
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("You can rest today.")

print(not is_weekend)

# Try it:
# Change has_id, is_weekend, and is_holiday.
