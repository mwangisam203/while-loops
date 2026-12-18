"""Lesson 28: Walk through a list backwards.

The last valid index is `len(items) - 1`. Decrease the index until it passes below zero.
"""

items = ["first", "middle", "last"]
i = len(items) - 1
while i >= 0:
    print(items[i])
    i -= 1
