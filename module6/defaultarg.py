# 7. DEFAULT ARGUMENTS

# Single Default Argument
def greet(name="Kani"):
    print("Hello", name)

greet()
greet("Priya")


# Multiple Parameters with Default Argument
def student(name, department="CSE"):
    print("Name:", name)
    print("Department:", department)

student("Kani")
student("Priya", "IT")


# Default Values in Addition
def add(a, b=10):
    return a + b

print("Result:", add(5))
print("Result:", add(5, 20))