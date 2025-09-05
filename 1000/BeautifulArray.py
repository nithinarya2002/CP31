import math
t = int(input())
for _ in range(t):
    n,k,b,s = map(int,input().split())
    ll = b*k
    ul = ll + k - 1
    if k == 1:
        if s!=b:
            print(-1)
    if s<ll:
        print(-1)
    else:
        arr = []
        mx = min(s,ul)
        arr.append(mx)
        bal = max(0,s-mx)
        tl = 1
        ele = k-1
        rem = 0
        if k == 1:
            if bal>0:
                print(-1)
            else:
                rem = n
                tl = n
        else:
            rem = math.ceil(bal/(k-1))
            tl += rem
        if tl>n:
            print(-1)
        else:
            for _ in range(rem-1):
                arr.append(ele)
            if k != 1 and rem>0:
                if bal%(k-1)!=0:
                    arr.append(bal%(k-1))
                else:
                    arr.append(ele)
            for i in range(n-tl):
                arr.append(0)
                
            print(*arr)
                
            

