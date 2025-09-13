n = int(input("Enter start range: "))
end = int(input("Enter end range: "))
for n in range(n, end+ 1):
    rev = 0
    num = n
    while num > 0:
        digit = num % 10   # get last digit
        rev = rev * 10 + digit
        num //= 10         # remove last digit
    if n == rev:           # check palindrome
        print(n, end=" ")
