# Problem: Read a number and print its multiplication table (1 to 10)
# Topic: loops (for, range)
# Date: 6 Dec 2026

n= int(input("Enter a number: "))
print("The multiplication table of", n, "is:")
for i in range(1, 11):
    print(n, "x", i, "=", n*i)
