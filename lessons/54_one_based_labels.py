"""Lesson 54: Make one-based labels from a zero-based index.

List indexes begin at zero, but people often count from one. Add one only when displaying the position.
"""

items = ["pen", "book", "mug"]
i = 0
while i < len(items):
    print("Item", i + 1, ":", items[i])
    i += 1
