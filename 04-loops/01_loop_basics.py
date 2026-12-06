# Notes: for loop with range() and while loop
# range(start, stop) -> stop is NOT included (range(1, 6) gives 1 to 5)
# Topic: loops (for, while)
# Date: 6 Dec 2026

#for i in range(start, stop):
    # loop body (4 space indent!)

for i in range(1, 6):
    print(i)
print()                 # move to a new line

# while loop: count down from 10 by 2
n = 10
while n > 0:
    print(n)
    n -= 2              # update n, otherwise the loop never ends
print()
