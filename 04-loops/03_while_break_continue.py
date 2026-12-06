# Notes: while loop, break and continue
# n % 10 -> last digit, n // 10 -> remove the last digit (use //, not /)
# Topic: loops (while, break, continue)
# Date: 6 Dec 2026

n = 2345
while n > 0:
    d = n % 10
    print(d)
    n = n // 10
print()
for i in range(1, 11):
    if i == 5:
        continue
    if i == 8:
        break
    print(i)
