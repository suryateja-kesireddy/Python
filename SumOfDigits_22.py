#22.Print sum of digits for numbers 1 to N. 
n=int(input("Enter a number: "))
for i in range(1, n+1):
    sum=0
    num=i
    while num > 0:
        digit = num % 10
        sum += digit
        num //= 10
    print(f"Sum of digits of {i} is {sum}")