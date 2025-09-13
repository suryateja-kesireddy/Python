#10.	Print an arithmetic progression (a, a+d, a+2d…).
a=int(input("Enter first term (a): "))
d=int(input("Enter common difference (d): "))
n=int(input("Enter number of terms (n): "))
for i in range(n):
    print(a + i*d, end=' ')
    