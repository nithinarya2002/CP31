t = int(input())
for _ in range(t):
    a = input()
    b = input()
    n = len(a)
    m = len(b)
    res = 0
    for i in range(n):
        ss = a[i]
        for j in range(i,n):
            if i!=j:
                ss += a[j]
            if j-i+1<=m:
                for k in range(m):
                    ss1 = b[k]
                    for l in range(k,m):
                        if k!=l:
                            ss1 += b[l]

                        if ss1 == ss:
                            res = max(res,j-i+1)
    print(m+n-2*res)
