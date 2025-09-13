#15.	Print series: 1, 11, 111, 1111...
n=int(input("Enter a number :"))
num = 1
for i in range(1, n+1):
    print(num, end = ' ')
    num = num *10 + 1
