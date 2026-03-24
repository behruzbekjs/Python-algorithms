s = []
for _ in range(3):
    s.extend(map(int, input().split()))
magic_squares = [
    [8, 1, 6, 3, 5, 7, 4, 9, 2],
    [6, 1, 8, 7, 5, 3, 2, 9, 4],
    [4, 9, 2, 3, 5, 7, 8, 1, 6],
    [2, 9, 4, 7, 5, 3, 6, 1, 8],
    [8, 3, 4, 1, 5, 9, 6, 7, 2],
    [4, 3, 8, 9, 5, 1, 2, 7, 6],
    [6, 7, 2, 1, 5, 9, 8, 3, 4],
    [2, 7, 6, 9, 5, 1, 4, 3, 8]
]
min_energy = 10**9
for magic in magic_squares:
    current_energy = 0
    for i in range(9):
        current_energy += abs(s[i] - magic[i])
    if current_energy < min_energy:
        min_energy = current_energy
print(min_energy)