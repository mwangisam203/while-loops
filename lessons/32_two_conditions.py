"""Lesson 32: Combine a bounds check with an item check.

Check that the index is valid before reading the item. The loop also stops when it reaches a negative value.
"""

values = [4, 7, -1, 3]
i = 0
while i < len(values) and values[i] >= 0:
    print(values[i])
    i += 1
