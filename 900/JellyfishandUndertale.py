t = int(input())
for _ in range(t):
    a,b,n = map(int,input().split())
    arr = [eval(x) for x in input().split()]
    arr.sort()
    cv = b
    res = 0
    for i in range(n):
        if cv+arr[i]>=a:
            res += cv
            cv = min(a-1,arr[i])
        else:
            cv += arr[i]-1
            res += 1
        # print(cv)
    res += cv
    print(res)