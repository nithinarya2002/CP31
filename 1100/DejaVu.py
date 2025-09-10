import math
t = int(input())
for _ in range(t):
    n,q = map(int,input().split())
    arr = [eval(x) for x in input().split()]
    q = [eval(x) for x in input().split()]
    mn = 31
    for x in q:
        if x>=mn:
            continue
        else:
            val = int(math.pow(2,x))
            for i in range(n):
                if arr[i]%val == 0:
                    arr[i] += val//2
            mn = x
    print(*arr)