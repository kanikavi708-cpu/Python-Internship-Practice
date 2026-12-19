# 15. ELSE WITH LOOPS

# For Loop with Else
print("\nFor Loop with Else")

for i in range(1, 4):
    print(i)
else:
    print("Loop Completed")


# While Loop with Else
print("\nWhile Loop with Else")

i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop Completed")


# Else with Break
print("\nElse with Break")

for i in range(1, 6):
    if i == 3:
        break
    print(i)
else:
    print("Loop Completed")