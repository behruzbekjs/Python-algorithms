n, m = map(int, input().split())
N, M = n + 1, m + 1
jami_yigindi = 0
for k in range(31):
    p = 2**k  
    blok = 2 * p
    bir_i = (N // blok) * p + max(0, (N % blok) - p)
    nol_i = N - bir_i
    
    bir_j = (M // blok) * p + max(0, (M % blok) - p)
    nol_j = M - bir_j
    
    jami_yigindi += (bir_i * nol_j + nol_i * bir_j) * p

print(jami_yigindi)