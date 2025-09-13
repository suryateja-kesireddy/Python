#19.	Print factorials from 1! to N!
n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact *= i
    print(f"{i}! = {fact}")