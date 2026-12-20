"""Lesson 80: Merge two sorted lists.

Compare the next unused value from each list. Append the smaller one, then add any values left over.
"""

left = [1, 4, 7]
right = [2, 3, 8]
merged = []
i = 0
j = 0
while i < len(left) and j < len(right):
    if left[i] < right[j]:
        merged.append(left[i])
        i += 1
    else:
        merged.append(right[j])
        j += 1
while i < len(left):
    merged.append(left[i])
    i += 1
while j < len(right):
    merged.append(right[j])
    j += 1
print(merged)
