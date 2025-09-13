#Print numbers between 1 to N having exactly 3 factors.
N = int(input("Enter n value: "))
for num in range(1, N+1):
    count = 0
    for i in range(1, num+1):
        if num % i == 0:
            count += 1
    if count == 3:
        print(num, end=" ")

