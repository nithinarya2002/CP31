from collections import *
t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    mx=max(Counter(arr).values())
    res = n-mx
    while mx<n:
        res += 1
        mx = 2*mx
    print(res)
        
    

