"""
Lesson 5: Type Conversion

Sometimes a value looks like a number but is actually text.
You can convert it when needed.
"""

print("Lesson 5: Type Conversion")

age_text = "25"
age_number = int(age_text)

print(age_text)
print(age_number + 1)

price_text = "19.99"
price = float(price_text)

print(price * 2)

number = 10
message = "The number is " + str(number)
print(message)

# Try it:
# Change age_text to your age as text, like "18".
