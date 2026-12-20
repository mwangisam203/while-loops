"""Lesson 84: Track opening and closing symbols.

Increase depth for an opening parenthesis and decrease for a closing one. A negative depth means a closing mark appeared too early.
"""

text = "(()())"
depth = 0
i = 0
balanced = True
while i < len(text) and balanced:
    if text[i] == "(":
        depth += 1
    elif text[i] == ")":
        depth -= 1
        if depth < 0:
            balanced = False
    i += 1
if depth != 0:
    balanced = False
print("Balanced:", balanced)
