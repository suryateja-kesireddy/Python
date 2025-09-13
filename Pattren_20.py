#20.Print pattern: 1, 2, 4, 7, 11, 16… (incremental diff)
n=int(input("Enter a number: "))
sum=1
diff=0
for i in range(1,n+1):
    print(sum, end=' ')
    diff += 1
    sum += diff