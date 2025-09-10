import math

def findAns(ps,k,n):
    ind = 1
    mx = 0
    mn = 1e18
    while k*ind-1<n:
        cs = ps[k*ind-1]
        if (ind-1)>0:
            cs -= ps[(ind-1)*k-1]
        mx = max(mx,cs)
        mn = min(mn,cs)
        ind += 1
    return int(mx-mn)
t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    ps = [0 for _ in range(n)]
    ps[0] = arr[0]
    for i in range(1,n):
        ps[i] = arr[i] + ps[i-1]
    res = 0
    for i in range(1,int(math.sqrt(n))+1):
        if n%i == 0:
            if i!=n//i:
                res = max(res,findAns(ps,i,n))
                res = max(res,findAns(ps,n//i,n))
            else:
                res = max(res,findAns(ps,i,n))
    print(res)