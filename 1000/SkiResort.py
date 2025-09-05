t = int(input())
for _ in range(t):
    n,k,q = map(int,input().split())
    arr = [eval(x) for x in input().split()]
    curl = 0
    res = 0
    for i in range(n-1,-1,-1):
        if arr[i]<=q:
            curl += 1
        else:
            curl = 0
        if curl-k>=0:
            res += curl-k+1
    print(res)

        
