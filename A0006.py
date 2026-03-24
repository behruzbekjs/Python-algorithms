n = int(input())
if n < 2:
    print("Bobur")
else:
    primes = [True] * (n + 1)
    count = 0
    for p in range(2, n + 1):
        if primes[p]:
            count += 1
            for i in range(p * p, n + 1, p):
                primes[i] = False
    if count % 2 == 1:
        print("Ali")
    else:
        print("Bobur")