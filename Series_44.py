#44.Series: Replace multiples of 3 with "Fizz", 5 with "Buzz".
n=int(input("Enter a number:"))
for i in range(1, n+1):
    if i % 3 == 0:
        print("Fizz", end=' ')
    elif i % 5 == 0:
        print("Buzz", end=' ')
    else:
        print(i, end=' ')
