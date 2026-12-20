"""Lesson 83: Stop when neighboring characters match.

Compare each character with the next one. The `i + 1` access is safe because the condition stops before the final index.
"""

text = "planetee"
i = 0
while i < len(text) - 1 and text[i] != text[i + 1]:
    i += 1
if i < len(text) - 1:
    print("Repeated letter:", text[i])
else:
    print("No repeated neighbors")
