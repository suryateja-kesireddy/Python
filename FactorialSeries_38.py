#38.	Series: 1, 2, 6, 24, 120… (factorial series)
n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact *= i
    print(fact, end=' ')