"""Lesson 33: Reset an inner counter for each row.

The inner loop starts at zero for every row. That is why `column` is created inside the outer loop.
"""

row = 1
while row <= 3:
    column = 1
    row_total = 0
    while column <= 2:
        row_total += row * column
        column += 1
    print("Row", row, "total:", row_total)
    row += 1
