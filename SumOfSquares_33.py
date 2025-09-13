#33.	Series: 1² + 2² + 3² + ... up to N
n=int(input("Enter a number: "))
sum=0
for i in range(1, n+1):
    sum += i**2
print(sum)