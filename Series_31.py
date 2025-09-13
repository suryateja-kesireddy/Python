#31.	Series: 100, 95, 91, 88... (decrement by +1, +2, +3)
n=int(input("Enter a number: "))
num=100
decrement=5
for i in range(1,n+1):
    print(num, end=' ')
    num -= decrement
    decrement -= 1
    if decrement == 0:
        break