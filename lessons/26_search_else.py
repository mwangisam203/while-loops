"""Lesson 26: Tell whether a search succeeded.

The `else` belongs to the while loop. It runs only when the loop ends without hitting `break`.
"""

names = ["Ari", "Bo", "Cy"]
i = 0
while i < len(names):
    if names[i] == "Bo":
        print("Found Bo")
        break
    i += 1
else:
    print("Bo was not found")
