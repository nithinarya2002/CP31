t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    cnt = 0
    res = 0
    prev = s[0]
    for x in s:
        if x==prev:
            cnt += 1
        else:
            res = max(res,cnt)
            prev = x
            cnt = 1
    res = max(res,cnt)
    print(res+1)
