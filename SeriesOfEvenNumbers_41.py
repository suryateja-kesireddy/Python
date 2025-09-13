#41.	Series with numbers having all even digits.
n=int(input("Enter a number: "))
count=0
num=2
while count < n:
    if num % 2 == 0:
        print(num, end=' ')
        count += 1
    num += 1