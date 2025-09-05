t = int(input())
for _ in range(t):
    n,k = map(int,input().split())
    arr =[eval(x) for x in input().split()]
    for i in range(n):
        arr[i] = arr[i]%k
    st = []
    for i in range(n):
        st.append([arr[i],i+1])
    res = []
    bal = []
    for i in range(n):
        if arr[i] == 0:
            res.append(i+1)
        else:
            bal.append([i+1,arr[i]])
    bal.sort()
    bal.sort(key = lambda x:x[1],reverse = True)
    for x in bal:
        res.append(x[0])
    print(*res)