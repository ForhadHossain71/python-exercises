# Problem: Read a number and print the sum of its digits (1234 -> 1 + 2 + 3 + 4 = 10)
# Also prints each digit from last to first
# Topic: loops (while), % 10 and // 10
# Date: 6 Dec 2026

n = int(input("Enter a number: "))
sum = 0
while n > 0:
    d = n % 10
    sum += d
    print(d)
    n = n // 10
print("Sum of digits:", sum)
