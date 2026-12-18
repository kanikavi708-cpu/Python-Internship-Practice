# MODULE 3 - OPERATORS IN PYTHON

# 1. Arithmetic Operators
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# 2. Assignment Operators
x = 10

x += 5
print("Addition Assignment:", x)

x -= 3
print("Subtraction Assignment:", x)

x *= 2
print("Multiplication Assignment:", x)

x /= 4
print("Division Assignment:", x)

x = 10
x //= 3
print("Floor Division Assignment:", x)

x = 10
x %= 3
print("Modulus Assignment:", x)

x = 2
x **= 3
print("Exponentiation Assignment:", x)


# 3. Comparison Operators
a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# 4. Logical Operators
x = 10

print(x > 5 and x < 20)
print(x > 5 or x < 2)
print(not(x > 5))


# 5. Identity Operators
a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)
print(a is c)
print(a is not c)


# 6. Membership Operators
numbers = [10, 20, 30, 40]

print(20 in numbers)
print(50 in numbers)
print(50 not in numbers)


# 7. Bitwise Operators
a = 5
b = 3

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)


# 8. Operator Precedence
print(10 + 2 * 3)
print((10 + 2) * 3)
print(20 - 4 / 2)
print(2 ** 3 * 2)
print(15 + 10 // 2)