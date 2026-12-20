"""Lesson 58: Count letters in a word.

The index visits each character once. `len` gives the number of characters to visit.
"""

word = "loops"
letter_count = 0
i = 0
while i < len(word):
    letter_count += 1
    i += 1
print("Letters:", letter_count)
