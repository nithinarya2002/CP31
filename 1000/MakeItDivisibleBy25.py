t = int(input())
for _ in range(t):
    n = int(input())
    s = str(n)
    # first keeping 5
    l = len(s)
    cnt1 = 0
    prev = ''
    for i in range(l-1,-1,-1):
        if prev == '5':
            if s[i]!='2' and s[i]!='7':
                cnt1 += 1
            else:
                break
        else:
            if s[i]!='5':
                cnt1 += 1
            else:
                prev = '5'
    
    # keeping 0
    cnt2 = 0
    prev = ''
    for i in range(l-1,-1,-1):
        if prev == '0':
            if s[i]!='0' and s[i]!='5':
                cnt2 += 1
            else:
                break
        else:
            if s[i]!='0':
                cnt2 += 1
            else:
                prev = '0'
    print(min(cnt1,cnt2))
    
        