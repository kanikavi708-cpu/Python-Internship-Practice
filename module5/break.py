# 13. BREAK STATEMENT

# Break in For Loop
print("\nBreak in For Loop")

for i in range(1, 6):
    if i == 3:
        break
    print(i)


# Break in While Loop
print("\nBreak in While Loop")

i = 1

while i <= 5:
    if i == 4:
        break
    print(i)
    i += 1


# Stop Loop at 5
print("\nStop at 5")

for num in range(1, 11):
    if num == 5:
        break
    print(num)