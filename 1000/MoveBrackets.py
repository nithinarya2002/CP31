import math
t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    ls = [0 for _ in range(n)]
    rs = [0 for _ in range(n)]
    for i,x in enumerate(s):
        if x=='(':
            ls[i] = 1
        else:
            rs[i] = 1
        if i-1>=0:
            ls[i]+=ls[i-1]
        if i-1>=0:
            rs[i] += rs[i-1]
    res = 0
    for i in range(n):
        res = max(res,rs[i]-ls[i])
    print(res)
   
        