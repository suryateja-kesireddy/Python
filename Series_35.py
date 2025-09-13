#35.	Print series: 2, 6, 12, 20, 30… (i*(i+1))
n=int(input("Enter a number: "))
for i in range(1,n+1):
    print(i*(i+1), end=' ')
