# 11. LAMBDA FUNCTIONS

# Addition
add = lambda a, b: a + b
print("Addition:", add(10, 20))


# Square
square = lambda x: x * x
print("Square:", square(5))


# Multiplication
multiply = lambda a, b: a * b
print("Multiplication:", multiply(5, 4))


# Even or Odd
check = lambda x: "Even" if x % 2 == 0 else "Odd"

print("Result:", check(8))
print("Result:", check(5))