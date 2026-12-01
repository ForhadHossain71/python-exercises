# Problem: Read name, completed credits and CGPA, then show progress out of 148 credits
# Bonus: remaining credits
# Topic: variables, input(), int() / float(), f-string with :.2f
# Date: 2 Dec 2026

MAX_CREDITS = 148
name = input("Enter your name: ")
credits = int(input("Enter your current credits: "))
cgpa = float(input("Enter your current CGPA: "))
progress = (credits * 100) / MAX_CREDITS
remaining_credits = MAX_CREDITS - credits
print(f"{name}! You have completed {progress:.2f}% of your degree requirements. You have {remaining_credits} credits remaining. Your current CGPA is {cgpa:.2f}.")
