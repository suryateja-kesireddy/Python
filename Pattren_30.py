#30.	Print repeating pattern: 1 2 3 1 2 3...

n = int(input("Enter how many terms: "))

for i in range(1, n+1):
    print((i-1) % 3 + 1, end=" ")
