n_input = input().split()
if n_input:
    n = int(n_input[0])
    for _ in range(n):
        coords = input().split()
        if not coords:
            continue  
        ax = int(coords[0])
        ay = int(coords[1])
        bx = int(coords[2])
        by = int(coords[3])
        new_ax = 2 * bx - ax
        new_ay = 2 * by - ay
        print(new_ax, new_ay)