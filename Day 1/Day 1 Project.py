# Student Profile And Calculator

print("Welcome to Student Profile and Calculator")

Name = input("Enter Your Name:")
Age = int(input("Enter Your Age:"))

Py_marks = int(input("Enter Your Python Marks:"))
Maths_marks = int(input("Enter Your Maths Marks:"))
Ai_marks = int(input("Enter Your AI Marks:"))

Total = Py_marks + Maths_marks + Ai_marks
Average = Total / 3

print("Student Name:", Name)
print("Student Age:", Age)
print("Total Marks:", Total)
print("Average Marks:", Average)