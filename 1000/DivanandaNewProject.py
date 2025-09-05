t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    res = [0 for _ in range(n+1)]
    st = []
    for i in range(n):
        st.append([i,arr[i]])
    st.sort(key = lambda x:x[1],reverse=True)
    pos = 1
    neg = -1
    ans = 0
    for i in range(n):
        if i%2 == 0:
            res[st[i][0]+1] = pos
            ans += pos * st[i][1]
            pos += 1
        else:
            res[st[i][0]+1] = neg
            ans += -neg*st[i][1]
            neg -= 1
    print(2*ans)
    print(*res)