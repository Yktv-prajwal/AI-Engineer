# Todays Goal: Learn to Make Program That Think Logically Using Conditions and loops

# 1. Conditions (if,elif,else) : Conditions Allows Program To make Decisions
# A. If Statement

age = int(input("Enter Your Age:"))
if age >= 18:
    print("You are Eligible to Vote")

print("-" * 50)
# B. If-Else Statement

Age = int(input("Enter Your Age:"))
if Age >= 18:
    print("Adult")
else:
    print("Minor")

print("-" * 50)

# C. If-Elif-Else Statement

marks = int(input("Enter Your Marks:"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")    
else:
    print("Grade FAIL")


print("-" * 50 )

# 2. Comparison Operators

a = 10
b = 20

print(a>b)
print(a<b)
print(a==b)
print(a!=b)

print("-" * 50)

# 3. Logical Operators -- and,or,not
# And

marks = int(input("Enter Your Marks:"))
attendance = int(input("Enter Your Attendance Percentage:"))

if marks >= 75 and attendance >= 60:
    print("You are Eligible for Exam")  
else:
    print("You are Not Eligible for Exam")

# OR
age =int(input("Enter Your Age:"))
if age < 18 or age > 60:
    print("You are Not Eligible for Job")
else:
    print("You are Eligible for Job")


print("-" * 50)


# 4. Loops in Python -- for,while

# For Loop

for i in range (5):
    print(i)

number = int(input("Enter a Number:"))
for i in range(1,11):
    print(number,"*",i,"=",number*i)

# While Loop

i = 5
while i >= 1:
    print(i)
    i -= 1


# Break And Continue Statement

# Break
for i in range(1,11):
    if i == 5:
        break
    print(i)

# Continue

for i in range(1,6):
    if i == 3:
        continue
    print(i)