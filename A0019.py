t = int(input())

for _ in range(t):
    a, b, c = map(int, input().split())
    
    x, y = a, b
    while y:
        x, y = y, x % y
    ekub = x
    
    if c <= max(a, b) and c % ekub == 0:
        print("YES")
    else:
        print("NO")