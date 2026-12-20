"""Lesson 60: Stop at the first matching item.

Save the index and use `break` as soon as the target is found. The loop does not need to inspect later items.
"""

colors = ["blue", "green", "blue", "red"]
i = 0
first_blue = -1
while i < len(colors):
    if colors[i] == "blue":
        first_blue = i
        break
    i += 1
print("First blue index:", first_blue)
