#43.Series: reverse the digits of Fibonacci numbers.
n = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(n):
    # Reverse digits
    temp = a
    rev = 0
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    print(rev, end=" ")
    
    # Next Fibonacci
    a, b = b, a + b
