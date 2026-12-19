"""Lesson 47: Check for an empty list before indexing.

An empty list has no item at index zero. Check its length before reading the first value.
"""

values = []
if len(values) == 0:
    print("There are no values to process")
else:
    i = 0
    while i < len(values):
        print(values[i])
        i += 1
