t = int(input())
for _ in range(t):
    n = int(input())
    a = [eval(x) for x in input().split()]
    b = [eval(x) for x in input().split()]
    dica = {}
    dicb = {}
    prev = a[0]
    cnt = 0
    for x in a:
        if prev == x:
            cnt += 1
        else:
            cnt = 1
            prev = x
        dica[x] = max(cnt,dica.get(x,0))
    prev = b[0]
    cnt = 0
    for x in b:
        if prev == x:
            cnt += 1
        else:
            cnt = 1
            prev = x
        dicb[x] = max(cnt,dicb.get(x,0))
    # print(dica,dicb)
    res = 0
    for k,v in dica.items():
        res = max(res,v+dicb.get(k,0))
    for k,v in dicb.items():
        res = max(res,v)
    print(res)

    


