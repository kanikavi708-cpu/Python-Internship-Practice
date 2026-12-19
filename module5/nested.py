# 12. NESTED LOOPS

# Basic Nested Loop
print("\nNested Loop Example")

for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)


# Star Pattern
print("\nStar Pattern")

for i in range(3):
    for j in range(3):
        print("*", end=" ")
    print()


# Number Pattern
print("\nNumber Pattern")

for i in range(1, 4):
    for j in range(1, 4):
        print(j, end=" ")
    print()