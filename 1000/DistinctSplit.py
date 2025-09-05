t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    ps = [[0 for i in range(26)]for _ in range(n)]
    ss = [[0 for i in range(26)]for _ in range(n)]
    for i in range(n):
        ps[i][ord(s[i])-97] = 1
        if i-1>=0:
            for j in range(26):
                ps[i][j] = ps[i-1][j] or ps[i][j]
    
    for i in range(n-1,-1,-1):
        ss[i][ord(s[i])-97] = 1
        if i+1<n:
            for j in range(26):
                ss[i][j] = ss[i+1][j] or ss[i][j]
    
    res = 0
    for i in range(n):
        ls = 0
        rs = 0
        for j in range(26):
            if ps[i][j] == 1:
                ls += 1
            
            if i+1<n and  ss[i+1][j] == 1:
                rs += 1
        res = max(res,ls+rs)
    print(res)