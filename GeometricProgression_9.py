#9.	Print a geometric progression (a, ar, ar²…).
a=int(input("Enter a number: "))
r=int(input("Enter the common ratio: "))
n=int(input("Enter the number of terms: "))
for i in range(n):
    print(a*(r**i), end=' ')
