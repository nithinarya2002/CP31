t = int(input())
for _ in range(t):
    a,b = map(int,input().split())
    res = 1e9
    for i in range(0,32):
        temp = i
        val = b+i
        a1 = a
        if val == 1:
            continue
        else:
            while a1>0:
                a1 = a1//val
                temp += 1
        res = min(res,temp)
    print(res)
            
