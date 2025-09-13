#Print series: 2, 3, 5, 7, 11... (prime series)
n=int(input("Enter a number: "))
count = 0
num = 2
while count < n:
    divisor_count = 0
    for i in range(1,num+1):
        if num % i == 0:
            divisor_count += 1
    if divisor_count == 2:
     print(num, end=' ')
     count += 1
    num += 1
        
