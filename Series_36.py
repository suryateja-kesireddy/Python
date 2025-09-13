#36.	Series: 1, 3, 6, 10, 15… (triangular numbers)
n=int(input("Enter a number: "))
sum=1
for i in range(2,n+1):
    print(sum, end=' ')
    sum += i