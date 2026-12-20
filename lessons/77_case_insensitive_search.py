"""Lesson 77: Compare text without worrying about letter case.

Normalize both strings with `lower` so uppercase and lowercase letters compare the same way.
"""

names = ["Ari", "BO", "Cy"]
target = "bo"
i = 0
found = False
while i < len(names) and not found:
    if names[i].lower() == target.lower():
        found = True
    i += 1
print("Name found:", found)
