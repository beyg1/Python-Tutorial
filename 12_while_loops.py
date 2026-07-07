"""
Lesson 12: While Loops

A while loop repeats while a condition is True.
Be careful: if the condition never becomes False, the loop never stops.
"""

print("Lesson 12: While Loops")

count = 1

while count <= 5:
    print(count)
    count = count + 1

print("Done")

print()
password = ""

while password != "python":
    password = "python"
    print("Password checked.")

print("Access granted.")

# Try it:
# Change the first count value or the stopping number.
