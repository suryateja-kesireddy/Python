#8.	Print Tribonacci series up to N terms.
n=int(input("Enter a number: "))
a, b, c = 0, 1, 1
for i in range(1, n+1):
    print(a, end=' ')
    a, b, c = b, c, a + b + c
    
