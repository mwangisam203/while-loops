"""Small, runnable examples for learning Python while loops.

Run this file from top to bottom. Each numbered section shows one useful trick.
"""

# 01. Start the counter where you want the output to begin.
# A while loop repeats as long as its condition is true.
i = 0
while i < 5:
    print(i)
    i += 1

# 02. Use <= when the last number should be included.
# < stops before 5; <= includes 5.
i = 1
while i <= 5:
    print(i)
    i += 1

# 03. Use += 1 to make the counter easier to read.
# This is the short form of: i = i + 1
i = 0
while i < 3:
    print("step", i)
    i += 1

# 04. Count down by moving toward the stopping point.
# A countdown needs a decreasing counter and a matching condition.
seconds = 3
while seconds > 0:
    print(seconds)
    seconds -= 1
print("Go!")

# 05. Choose the step size to skip numbers.
# Add 2 each time to visit only the even numbers.
number = 0
while number <= 8:
    print(number)
    number += 2

# 06. Use len() when walking through a list by index.
fruits = ["apple", "banana", "cherry"]
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1

# 07. Check the item before moving to the next index.
# The index starts at 0, so it points at the first item.
colors = ["red", "green", "blue"]
i = 0
while i < len(colors):
    print(i, colors[i])
    i += 1

# 08. Use break when you have found what you need.
numbers = [4, 7, 9, 12]
i = 0
while i < len(numbers):
    if numbers[i] == 9:
        print("Found 9")
        break
    i += 1

# 09. Use continue to skip one item.
# Move past 3 without printing it.
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# 10. Advance the index before continue.
# If continue runs, the index still has to change or the loop gets stuck.
fruits = ["apple", "banana", "cherry"]
i = 0
while i < len(fruits):
    fruit = fruits[i]
    i += 1
    if fruit == "banana":
        continue
    print(fruit)

# 11. Keep a running total in a separate variable.
prices = [3, 5, 2]
total = 0
i = 0
while i < len(prices):
    total += prices[i]
    i += 1
print("Total:", total)

# 12. Count matches without changing the list.
scores = [8, 10, 6, 10]
count = 0
i = 0
while i < len(scores):
    if scores[i] == 10:
        count += 1
    i += 1
print("Perfect scores:", count)

# 13. Walk through text one character at a time.
word = "loop"
i = 0
while i < len(word):
    print(word[i])
    i += 1

# 14. Put one loop inside another for rows and columns.
# The inner counter starts over for every row.
row = 1
while row <= 2:
    column = 1
    while column <= 3:
        print(row, column)
        column += 1
    row += 1

# 15. Use a flag when the stopping condition is found inside the loop.
numbers = [2, 4, 7, 8]
found_odd = False
i = 0
while i < len(numbers) and not found_odd:
    if numbers[i] % 2 == 1:
        found_odd = True
    i += 1
print("Found an odd number:", found_odd)

# 16. Use while-else for a search that did not break.
# The else block runs only if the loop finishes without break.
numbers = [2, 4, 6]
i = 0
while i < len(numbers):
    if numbers[i] == 5:
        print("Found it")
        break
    i += 1
else:
    print("5 was not in the list")

# 17. Make sure every loop can eventually become false.
# Updating i is what lets this loop finish.
i = 0
while i < 3:
    print(i)
    i += 1  # Without this update, i stays 0 forever.

# 18. Limit retries with a counter.
attempts = 0
while attempts < 3:
    print("Attempt", attempts + 1)
    attempts += 1
print("Retry limit reached")

# 19. Combine a condition with a useful stopping limit.
# Stop when the target appears, or when the list runs out.
values = [3, 6, 9, 12]
target = 9
i = 0
while i < len(values) and values[i] != target:
    i += 1
if i < len(values):
    print("Found at index", i)
else:
    print("Not found")

# 20. Wrap a repeated while-loop task in a function.
def print_countdown(start):
    while start > 0:
        print(start)
        start -= 1
    print("Done")

print_countdown(3)

# 21. Practice: build a sum by doubling each step.
# Start at 1 and double until the value passes 20.
value = 1
total = 0
while value <= 20:
    total += value
    value *= 2
print("Sum of 1, 2, 4, 8, 16:", total)

