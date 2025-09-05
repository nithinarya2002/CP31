t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    cnt = 0
    dic = {}
    res = 0
    for i,x in enumerate(s):
        dic[x] = dic.get(x,0)+1
        if dic[x] == 1:
            cnt += 1
        res += cnt
    print(res)
        