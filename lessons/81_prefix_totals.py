"""Lesson 81: Save the total after every item.

Append the running total after each value. The result shows how the total grows across the list.
"""

values = [3, 1, 4]
prefix_totals = []
total = 0
i = 0
while i < len(values):
    total += values[i]
    prefix_totals.append(total)
    i += 1
print(prefix_totals)
