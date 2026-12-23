count = 1
total = 0

# BUG: The while statement was missing a colon; added ':' to start the loop block.
# BUG: The condition used < 5 and skipped 5; changed it to <= 5.
while count <= 5:
    total = total + count
    count = count + 1

# BUG: Python cannot concatenate a string and an integer directly; convert total with str().
print("Sum of 1 to 5 is: " + str(total))
