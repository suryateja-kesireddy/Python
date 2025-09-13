#Print series: 1/2, 2/3, 3/4, 4/5...
n=int(input("Enter a number: "))
for i in range(1, n+1):
    print(f"{i}/{i+1}", end=' ')