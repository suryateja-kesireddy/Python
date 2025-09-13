a=int(input("Enter the first seed: "))
b=int(input("Enter the second seed: "))
n=int(input("Enter number of terms: "))
for i in range(n):
    print(a, end=' ')
    a, b = b, a + b