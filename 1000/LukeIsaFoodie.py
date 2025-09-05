import math
t = int(input())
for _ in range(t):
    n,x = map(int,input().split())
    arr = [eval(x) for x in input().split()]
    res = 0
    mn = arr[0]
    mx = arr[0]
    for i in range(n):
        val1 = abs(arr[i]-mn)
        val2 = abs(arr[i]-mx)
        if math.ceil(val1/2)>x or math.ceil(val2/2)>x:
            res += 1
            mn = arr[i]
            mx = arr[i]
        else:
            mn = min(mn,arr[i])
            mx = max(mx,arr[i])
    print(res)
