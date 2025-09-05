t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    res = [arr[0]]
    for i in range(1,n):
        if res[-1]<=arr[i]:
            res.append(arr[i])
        else:
            res.append(arr[i])
            res.append(arr[i])
    print(len(res))
    print(*res)