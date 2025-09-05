t = int(input())
for _ in range(t):
    s = input()
    prev = s[0]
    cnt = 0
    for x in s:
        if prev!=x:
            if cnt>0:
                cnt -= 1
            else:
                cnt += 1
        prev = x
    if cnt == 0:
        print(s)
    else:
        res = list(s)
        if prev == 'a':
            res[-1] = 'b'
        else:
            res[-1] = 'a'
        print(''.join(res))