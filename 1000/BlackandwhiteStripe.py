t = int(input())
for _ in range(t):
    n,k = map(int,input().split())
    s = input()
    arr = [0 for _ in range(n)]
    for i,x in enumerate(s):
        if x == 'B':
            arr[i] = 1
        if i-1>=0:
            arr[i] += arr[i-1]
    res = 1e9
    for i in range(k-1,n): 
        val = arr[i]
        if i-k>=0:
            val -= arr[i-k]
        val = k-val
        res = min(res,val)
    print(res)