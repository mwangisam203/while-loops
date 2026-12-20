"""Lesson 72: Update an average as values arrive.

After each new value, adjust the old average by a fraction of the difference. This avoids storing a second total.
"""

values = [4, 8, 6]
average = 0
count = 0
i = 0
while i < len(values):
    count += 1
    average += (values[i] - average) / count
    i += 1
print("Average:", average)
