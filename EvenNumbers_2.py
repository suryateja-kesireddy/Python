#2.	Print upto n even numbers.
n=int(input("Enter N Value: "))
for i in range(1, n+1):
    if i % 2 == 0:
        print(i, end=' ')