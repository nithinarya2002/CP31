t = int(input())
for _ in range(t):
    n,p = map(int,input().split())
    a = [eval(x) for x in input().split()]
    b = [eval(x) for x in input().split()]
    arr = []
    for i in range(n):
        arr.append([a[i],b[i]])
    arr.sort(key = lambda x:x[1]) 
    cnt = n-1  
    res = p
    ind = 0
    while cnt>0:
        if arr[ind][1]<=p:
            res += arr[ind][1]*(min(cnt,arr[ind][0]))
            cnt = max(0,cnt-arr[ind][0])
            ind += 1
        else:
            res += p*cnt
            break
    print(res)
