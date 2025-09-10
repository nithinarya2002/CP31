t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    b = []
    for x in arr:
        if x&1 == 1:
            b.append(1)
        else:
            b.append(0)
    cs = arr[0]
    res = arr[0]
    for i in range(1,n):
        if b[i-1]!=b[i]:
            if cs+arr[i]<arr[i]:
                cs = arr[i]
            else:
                cs += arr[i]
        else:
            cs = arr[i]
        res = max(res,cs)
    print(res)
            
