t_input = input().split()
if t_input:
    t = int(t_input[0])
    for _ in range(t):
        n = int(input())
        if n % 2 != 0:
            print(0)
            continue
        a = 0
        while n % 2 == 0:
            a += 1
            n //= 2
        toq_boluvchilar = 1
        d = 3
        while d * d <= n:
            if n % d == 0:
                count = 0
                while n % d == 0:
                    count += 1
                    n //= d
                toq_boluvchilar *= (count + 1)
            d += 2
        if n > 1:
            toq_boluvchilar *= 2
        print(a * toq_boluvchilar)