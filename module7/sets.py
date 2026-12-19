# Part 8 - Sets in Python

# Creating a Set
numbers = {10, 20, 30, 10}
print(numbers)

# Adding Elements
numbers.add(40)
print(numbers)

# Adding Multiple Elements
numbers.update([50, 60])
print(numbers)

# Removing Elements
numbers.remove(20)
print(numbers)

numbers.discard(100)
print(numbers)

# Set Operations
a = {1, 2, 3}
b = {3, 4, 5}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric Difference:", a ^ b)

# Finding Length
print(len(a))