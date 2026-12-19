# 14. CONTINUE STATEMENT

# Skip Number 3
print("\nSkip Number 3")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# Print Odd Numbers
print("\nOdd Numbers")

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)


# Continue in While Loop
print("\nContinue in While Loop")

i = 0

while i < 5:
    i += 1

    if i == 3:
        continue

    print(i)