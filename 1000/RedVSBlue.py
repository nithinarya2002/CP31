import math
t = int(input())
for _ in range(t):
    n,r,b = map(int,input().split())
    res = ''
    while r>0:
        cs = math.ceil(r/(b+1))
        res+='R'*(min(r,cs))
        r = max(0,r-cs)
        if b>0:
            res += 'B'
            b -= 1
    if b>0:
        res += 'B'*b
    print(res)
