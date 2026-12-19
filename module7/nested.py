# Part 10 - Nested Data Structures

# Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

print(numbers[0][1])
print(numbers[1][2])


# Nested Dictionary
students = {
    "student1": {
        "name": "Kani",
        "age": 20
    },
    "student2": {
        "name": "Priya",
        "age": 21
    }
}

print(students["student1"]["name"])
print(students["student2"]["age"])


# List Inside Dictionary
student = {
    "name": "Kani",
    "subjects": ["Python", "Java", "SQL"]
}

print(student["subjects"][0])


# Dictionary Inside List
student_list = [
    {"name": "Kani", "age": 20},
    {"name": "Priya", "age": 21}
]

for student in student_list:
    print(student["name"], student["age"])