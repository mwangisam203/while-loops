"""Lesson 45: Compare matching positions from both ends.

Move the left index right and the right index left. Stop early when a pair does not match.
"""

word = "level"
left = 0
right = len(word) - 1
is_palindrome = True
while left < right:
    if word[left] != word[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1
print("Is a palindrome:", is_palindrome)
