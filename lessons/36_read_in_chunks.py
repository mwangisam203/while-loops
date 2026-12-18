"""Lesson 36: Process a list in small groups.

Increase the starting index by the group size. A slice can safely contain fewer than three values at the end.
"""

items = ["a", "b", "c", "d", "e"]
start = 0
while start < len(items):
    group = items[start:start + 3]
    print(group)
    start += 3
