t = int(input())
for _ in range(t):
    s = input()
    n = len(s)
    oc = s.count('1')
    zc = s.count('0')
    if oc == zc:
        print(0)
    elif oc == n or zc == n:
        print(n)
    else:
        res = ''
        for x in s:
            if x == '0':
                if oc>0:
                    res += '1'
                    oc -= 1
                else:
                    break
            else:
                if zc>0:
                    res += '0'
                    zc -= 1
                else:
                    break
        print(n-len(res))
                    