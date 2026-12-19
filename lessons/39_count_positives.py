"""Lesson 39: Count values that pass a check.

Visit every number once and add one to the count only when the value is positive.
"""

values = [-2, 0, 4, 7, -1]
positive_count = 0
i = 0
while i < len(values):
    if values[i] > 0:
        positive_count += 1
    i += 1
print("Positive values:", positive_count)
