def bs(tar,a,n):
    l = 0
    h = n-1
    while l<=h:
        mid = (l+h)//2
        if a[mid]<tar:
            if mid+1<n and a[mid+1]>tar:
                return a[mid+1]
            else:
                l = mid+1
        else:
            if mid-1>=0 and a[mid-1]<tar:
                return a[mid]
            else:
                h = mid-1
    # print("mid,tar",a[mid],tar)
    if a[mid]<tar:
        return a[0]
    return a[mid]


t = int(input())
for _ in range(t):
    n, c = input().split()
    n = int(n)
    s = input()
    g = []
    y = []
    r = []
    for i,x in enumerate(s):
        if x == 'g':
            g.append(i)
        elif x == 'y':
            y.append(i)
        else:
            r.append(i)
    lt = len(g)
    res = 0
    if c == 'g':
        print(0)
    else:
        if c == 'y':
            for i in range(len(y)):
                st = bs(y[i],g,lt)
                if st>y[i]:
                    res = max(res,st-y[i])
                else:
                    res = max(res,n-1-y[i]+st+1)
        else:
            for i in range(len(r)):
                st = bs(r[i],g,lt)
                if st>r[i]:
                    res = max(res,st-r[i])
                else:
                    res = max(res,n-1-r[i]+st+1)
        print(res)