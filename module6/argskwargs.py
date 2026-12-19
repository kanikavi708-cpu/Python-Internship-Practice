# 9. *ARGS AND **KWARGS

# Using *args
def add(*args):
    total = 0

    for num in args:
        total += num

    print("Total:", total)

add(10, 20, 30)
add(5, 10, 15, 20)


# Using **kwargs
def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student(name="Kani", age=20, department="CSE")


# Combining Normal Arguments and *args
def display(name, *args):
    print("Name:", name)
    print("Marks:", args)

display("Kani", 85, 90, 95)