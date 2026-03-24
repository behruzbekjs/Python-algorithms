sonlar = list(map(int, input().split()))
jami_yigindi = sum(sonlar)
eng_kichik = min(sonlar)
eng_katta = max(sonlar)
min_yigindi = jami_yigindi - eng_katta
max_yigindi = jami_yigindi - eng_kichik
print(min_yigindi, max_yigindi)