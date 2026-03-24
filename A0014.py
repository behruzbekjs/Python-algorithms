t = int(input())
mod = 10**9 + 7
for _ in range(t):
    n = int(input())
    result = pow(n, 2, mod)
    print(result)