"""Lesson 65: Check whether values stay in order.

Compare each value with the one before it. A smaller next value means the list is not sorted ascending.
"""

values = [2, 4, 4, 9]
i = 1
is_sorted = True
while i < len(values) and is_sorted:
    if values[i] < values[i - 1]:
        is_sorted = False
    i += 1
print("Sorted ascending:", is_sorted)
