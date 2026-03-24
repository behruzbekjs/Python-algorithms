h1, m1, s1 = map(int, input().split())
h2, m2, s2 = map(int, input().split())
t1_sekund = h1 * 3600 + m1 * 60 + s1
t2_sekund = h2 * 3600 + m2 * 60 + s2
print(t2_sekund - t1_sekund)