"""Lesson 44: Build text from the end toward the start.

Start at the last valid character and move the index down after each one.
"""

word = "python"
reversed_word = ""
i = len(word) - 1
while i >= 0:
    reversed_word += word[i]
    i -= 1
print(reversed_word)
