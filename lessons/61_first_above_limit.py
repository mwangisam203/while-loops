"""Lesson 61: Find the first value above a limit.

Advance while values are at or below the limit. Check the final index before reading from the list.
"""

values = [3, 5, 8, 4]
limit = 6
i = 0
while i < len(values) and values[i] <= limit:
    i += 1
if i < len(values):
    print("First value above the limit:", values[i])
else:
    print("No value is above the limit")
