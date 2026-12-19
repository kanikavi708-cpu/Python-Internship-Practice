# 6. RETURN STATEMENT

# Function with Return
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition:", result)


# Find Square
def square(number):
    return number * number

print("Square:", square(5))


# Check Even or Odd
def check_even(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("Result:", check_even(7))


# Return Multiple Values
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)

print("Addition:", addition)
print("Subtraction:", subtraction)