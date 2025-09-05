import math
t = int(input())
for _ in range(t):
    n = int(input())
    bits = math.ceil(math.log(n,2))
    indp = (1<<bits-1)-1
    res = [0 for _ in range(n)]
    for i in range(n):
        if i<indp:
            res[i] = i+1
        elif i == indp:
            res[i] = 0
        else:
            res[i] = i
    print(*res)