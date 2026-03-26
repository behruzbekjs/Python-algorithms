MOD = 10**9 + 7
MAX = 2005  
fact = [1] * MAX
for i in range(2, MAX):
    fact[i] = (fact[i-1] * i) % MOD
t_data = input().split()
if t_data:
    t = int(t_data[0])
    
    for _ in range(t):
        line = input().split()
        if len(line) < 2:
            continue
        n_types = int(line[0])
        k_pick = int(line[1])
        
        n = n_types + k_pick - 1
        r = k_pick
        
        surat = fact[n]
        maxraj = (fact[r] * fact[n-r]) % MOD
        
        ans = (surat * pow(maxraj, MOD - 2, MOD)) % MOD
        print(ans)