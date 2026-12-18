attendance = int(input("Enter attendance: "))
mark = int(input("Enter mark: "))

if attendance >= 75 and mark >= 50:
    print("Eligible for Exam")
else:
    print("Not Eligible for Exam")