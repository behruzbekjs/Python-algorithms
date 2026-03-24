year = int(input())
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    day = 12
else:
    day = 13
print(f"{day:02d}/09/{year:04d}")