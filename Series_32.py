#32. Two pointer series: 1, 10, 2, 9, 3, 8...
n = int(input("Enter range: "))

start = 1
end = n

while start < end:
    print(start, end=" ")
    print(end, end=" ")
    start += 1
    end -= 1

if start == end:
    print(start)
