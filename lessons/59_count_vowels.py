"""Lesson 59: Count selected characters.

Check each character against a string of vowels. Convert to lowercase so uppercase vowels count too.
"""

word = "Education"
vowels = "aeiou"
count = 0
i = 0
while i < len(word):
    if word[i].lower() in vowels:
        count += 1
    i += 1
print("Vowels:", count)
