#45.Series: Print N terms where the digit sum is 7.
n=int(input("Enter a number: "))
count=0
num=1
while count < n:
    sum=0
    temp=num
    while temp > 0:
        digit = temp % 10
        sum += digit
        temp //= 10
    if sum == 7:
        print(num, end=' ')
        count += 1
    num += 1