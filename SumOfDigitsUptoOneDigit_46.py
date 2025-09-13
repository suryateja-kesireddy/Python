# Series: each term = sum of digits of previous

n = int(input("Enter starting number: "))

while n > 0:
    print(n, end=" ")
    if n < 10:   # stop when single digit
        break
    s = 0
    while n > 0:
        s += n % 10 # add last digit to sum
        n //= 10 # remove last digit
    n = s
