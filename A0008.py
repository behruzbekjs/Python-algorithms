data = input().split()
if len(data) == 2:
    n = int(data[0])
    k = int(data[1])
else:
    n = int(data[0])
    k = int(input())
print(k // n)