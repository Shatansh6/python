# Student Result Management System

print("=" * 40)
print("      STUDENT RESULT SYSTEM")
print("=" * 40)

name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")

marks = []

for i in range(1, 6):
    mark = int(input(f"Enter Subject {i} Marks: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)


if average >= 90:
    grade = "A+"
elif average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "Fail"

if lowest < 40:
    status = "FAIL"
else:
    status = "PASS"

print("\n")
print("=" * 40)
print("RESULT")
print("=" * 40)

print("Student :", name.title())
print("Roll No :", roll)

print("Marks :", marks)

print("Highest :", highest)
print("Lowest :", lowest)

print("Total :", total)
print("Average :", round(average,2))

print("Grade :", grade)
print("Status :", status)