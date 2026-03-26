students = {}

for i in range(1, 6):
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)

def grade(mark):
    if mark >= 90: return "A+"
    elif mark >= 75: return "A"
    elif mark >= 60: return "B"
    elif mark >= 50: return "C"
    else: return "Fail"

for name, marks in students.items():
    print(name, marks, grade(marks))

print("Topper:", topper)
print("Average:", round(average,2))
