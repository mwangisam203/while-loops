"""Lesson 41: Compare each item with its neighbor.

Begin at index one so `i - 1` points to a valid previous item.
"""

temperatures = [18, 20, 19, 23]
i = 1
while i < len(temperatures):
    change = temperatures[i] - temperatures[i - 1]
    print("Change:", change)
    i += 1
