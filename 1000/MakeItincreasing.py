t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    res = 0
    for i in range(n-1,0,-1):
        while arr[i-1]>=arr[i] and arr[i-1]!=0:
            arr[i-1] = arr[i-1]//2
            res += 1
        if arr[i-1]<arr[i]:
            continue
        else:
            res = -1
            break
    print(res)

