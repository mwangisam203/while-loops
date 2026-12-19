"""Lesson 48: Remember the most recent matching index.

Do not stop at the first match. Save each matching index so the final saved one is the last occurrence.
"""

values = [4, 7, 4, 9, 4]
target = 4
last_index = -1
i = 0
while i < len(values):
    if values[i] == target:
        last_index = i
    i += 1
print("Last index:", last_index)
