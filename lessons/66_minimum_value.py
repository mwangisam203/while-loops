"""Lesson 66: Find the smallest value.

Start with the first item as the smallest so far. Replace it whenever a lower value appears.
"""

values = [8, 3, 6, 1]
smallest = values[0]
i = 1
while i < len(values):
    if values[i] < smallest:
        smallest = values[i]
    i += 1
print("Smallest:", smallest)
