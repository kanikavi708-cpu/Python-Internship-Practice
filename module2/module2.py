# MODULE 2 - VARIABLES AND DATA TYPES

# 1. Variables
name = "Kani"
age = 20
mark = 85.5

print(name)
print(age)
print(mark)

# 2. Multiple Variable Assignment
a, b, c = 10, 20, 30
print(a, b, c)

x = y = z = 100
print(x, y, z)

# 3. Data Types
integer_value = 10
float_value = 10.5
string_value = "Python"
boolean_value = True

print(type(integer_value))
print(type(float_value))
print(type(string_value))
print(type(boolean_value))

# 4. Type Conversion
a = 10
b = float(a)
print(b)

c = 20.5
d = int(c)
print(d)

e = 100
f = str(e)
print(f)

# 5. User Input
student_name = input("Enter your name: ")
print("Welcome", student_name)

# 6. Type Casting
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

total = number1 + number2
print("Total:", total)