t_str = input().split()
if t_str:
    t = int(t_str[0])
    for _ in range(t):
        line = input().split()
        if not line:
            continue
        n = int(line[0])
        k = int(line[1])
        if k < n // 2:
            natija = 2 * k + 1
        else:
            natija = 2 * (n - 1 - k)
        print(natija)