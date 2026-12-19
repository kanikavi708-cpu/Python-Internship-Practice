# 5. FUNCTION ARGUMENTS

# Function Without Arguments
def greet():
    print("Hello Python")

greet()


# Function With One Argument
def welcome(name):
    print("Welcome", name)

welcome("Kani")
welcome("Priya")


# Function With Multiple Arguments
def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# Student Details
def student(name, department, age):
    print("Name:", name)
    print("Department:", department)
    print("Age:", age)

student("Kani", "CSE", 20)