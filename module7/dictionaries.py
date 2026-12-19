# Part 9 - Dictionaries in Python

# Creating a Dictionary
student = {
    "name": "Kani",
    "age": 20,
    "department": "CSE"
}

print(student)

# Accessing Values
print(student["name"])
print(student.get("age"))

# Adding Elements
student["city"] = "Ariyalur"
print(student)

# Updating Values
student["age"] = 21
print(student)

# Dictionary Methods
print(student.keys())
print(student.values())
print(student.items())

# Looping Through Dictionary
for key, value in student.items():
    print(key, value)

# Removing Elements
student.pop("city")
print(student)

# Finding Length
print(len(student))