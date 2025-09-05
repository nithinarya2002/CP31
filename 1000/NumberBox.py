t = int(input())
for _ in range(t):
    n,m = map(int,input().split())
    st = []
    for i in range(n):
        arr = [eval(x) for x in input().split()]
        st.append(arr)
    neg = 0
    ts = 0
    mn = 101
    zc = 0
    for i in range(n):
        for j in range(m):
            if st[i][j]<0:
                neg += 1
            if st[i][j]==0:
                zc += 1
            mn = min(mn,abs(st[i][j]))
            ts += abs(st[i][j])
    if neg%2==0:
        print(ts)
    else:
        if zc>0:
            print(ts)
        else:
            print(ts - 2*mn)

    