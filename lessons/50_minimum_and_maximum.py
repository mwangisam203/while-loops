"""Lesson 50: Track a minimum and maximum together.

Initialize both values from the first item, then update each as you scan. This example expects a non-empty list.
"""

values = [6, 2, 9, 4]
smallest = values[0]
largest = values[0]
i = 1
while i < len(values):
    if values[i] < smallest:
        smallest = values[i]
    if values[i] > largest:
        largest = values[i]
    i += 1
print("Smallest:", smallest)
print("Largest:", largest)
