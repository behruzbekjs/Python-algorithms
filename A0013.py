n = int(input())
n %= 86400
h = n // 3600
m = (n % 3600) // 60
s = n % 60
print(f"{h}:{m:02d}:{s:02d}")