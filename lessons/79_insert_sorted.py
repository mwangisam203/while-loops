"""Lesson 79: Insert a value in sorted order.

Find the first item that is not smaller than the new value. Insert there to keep the list sorted.
"""

values = [2, 5, 8, 12]
new_value = 7
i = 0
while i < len(values) and values[i] < new_value:
    i += 1
values.insert(i, new_value)
print(values)
