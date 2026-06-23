# Student Result Management System

name = input("Enter Student Name: ")

english = int(input("Enter English Marks: "))
hindi = int(input("Enter Hindi Marks: "))
maths = int(input("Enter Maths Marks: "))
chemistry = int(input("Enter Chemistry Marks: "))
computer = int(input("Enter Computer Marks: "))

total = english + hindi + maths + chemistry + computer
percentage = total / 5

print("\n----- STUDENT RESULT -----")
print("Student Name:", name)
print("Total Marks:", total, "/500")
print("Percentage:", percentage, "%")

# Grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

# Division and Result
if percentage >= 60:
    division = "First Division"
    result = "PASS"
elif percentage >= 45:
    division = "Second Division"
    result = "PASS"
elif percentage >= 33:
    division = "Third Division"
    result = "PASS"
else:
    division = "No Division"
    result = "FAIL"

print("Grade:", grade)
print("Division:", division)
print("Result:", result)