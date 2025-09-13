#Series: Print palindromes and their reverse side by side.

n = int(input("Enter range: "))

for num in range(1, n+1):
    temp = num
    rev = 0
    
    # reverse the number
    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10
    
    # check palindrome
    if num == rev:
        print(num, rev)
