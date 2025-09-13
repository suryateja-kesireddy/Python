#Series: Print terms of series where number is divisible by sum of its digits.
n = int(input("Enter how many terms: "))

count = 0
num = 1

while count < n:
    s = 0
    temp = num
    while temp > 0:
        s += temp % 10
        temp //= 10
    if num % s == 0:
        print(num, end=" ")
        count += 1
    num += 1
