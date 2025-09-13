#24.Print Armstrong numbers in a range.
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

for num in range(start, end + 1):
    temp = num
    digits = len(str(num))   # count digits in simple way
    total = 0
    
    while temp > 0:
        digit = temp % 10 # get last digit
        total += digit ** digits
        temp //= 10 # remove last digit
    
    if num == total:
        print(num, end=" ")
