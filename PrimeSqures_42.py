#42.Series: print prime squares only
n=int(input("Enter a number: "))
count = 0
num = 2
while count < n:
    divisor_count = 0
    for i in range(1,num+1):
        if num % i == 0:
            divisor_count += 1
    if divisor_count == 2:
     print(num**2, end=' ')
     count += 1
    num += 1
        
