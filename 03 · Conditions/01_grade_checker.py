# Problem: Read marks (0-100) and print the grade (A+, A, B+, B, C+, C, D+, D, F)
# Invalid marks (below 0 or above 100) -> show an error
# Topic: conditions (if / elif / else), comparison operators, and / or
# Date: 2 Dec 2026

marks = int(input("Enter your marks: "))
if marks >= 90 and marks <= 100:
    print("Grade: A+")
elif marks >= 85 and marks <= 89:
    print("Grade: A")
elif marks >= 80 and marks <= 84:
    print("Grade: B+")
elif marks >= 75 and marks <= 79:
    print("Grade: B")
elif marks >= 70 and marks <= 74:
    print("Grade: C+")
elif marks >= 65 and marks <= 69:
    print("Grade: C")
elif marks >= 60 and marks <= 64:
    print("Grade: D+")
elif marks >= 50 and marks <= 59:
    print("Grade: D")
elif marks > 100 or marks < 0:
    print("Invalid marks entered!")
else:
    print("Grade: F")
