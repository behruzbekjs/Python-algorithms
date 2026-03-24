memo = {}
try:
    line = input().split()
    if not line:
        exit()
    t = int(line[0])
except EOFError:
    exit()

for _ in range(t):
    try:
        n = int(input())
    except EOFError:
        break
    
    if n in memo:
        print(memo[n])
        continue

    queue = [("9", 9 % n)]
    visited = {9 % n}
    
    index = 0
    found = False
    while index < len(queue):
        curr_s, curr_r = queue[index]
        index += 1
        
        if curr_r == 0:
            print(curr_s)
            memo[n] = curr_s
            found = True
            break
        
        for digit in ["0", "9"]:
            new_r = (curr_r * 10 + int(digit)) % n
            
            if new_r not in visited:
                visited.add(new_r)
                queue.append((curr_s + digit, new_r))
        
        if found:
            break