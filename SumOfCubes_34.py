#34.	Series: 1³ + 2³ + 3³ + ... up to N
n=int(input("Enter a number: "))
sum=0
for i in range(1, n+1):
    sum += i**3
print(sum)