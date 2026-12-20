"""Lesson 67: Count a particular character in text.

A space is a character too. Compare each character with a single space and count the matches.
"""

sentence = "Loops help us practice"
spaces = 0
i = 0
while i < len(sentence):
    if sentence[i] == " ":
        spaces += 1
    i += 1
print("Spaces:", spaces)
