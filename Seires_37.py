#37.	Series: 1, 5, 14, 30, 55… (custom logic
n=int(input("Enter a number: "))
sum=1
for i in range(2,n+1):
    print(sum, end=' ')
    sum += i**2
