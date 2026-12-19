# 10. SCOPE OF VARIABLES

# Local Variable
def student():
    name = "Kani"
    print("Local Variable:", name)

student()


# Global Variable
name = "Python"

def display():
    print("Global Variable:", name)

display()
print("Outside Function:", name)


# Global Keyword
count = 10

def update():
    global count
    count = 20

update()
print("Updated Count:", count)