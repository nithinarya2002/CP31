import math
t = int(input())
for _ in range(t):
    a,b = map(int,input().split())
    res = a-1
    xorval = 0
    if res%4 == 0:
        xorval = res
    elif res%4 == 1:
        xorval = 1
    elif res%4 == 2:
        xorval = res+1
    else:
        xorval = 0
    
    res += 1
    val = 0
    for bp in range(32):
        if (b>>bp)&1 == 1:
            if (xorval>>bp)&1 == 0:
                val = val | 1<<bp
        else:
            if (xorval>>bp)&1 == 1:
                val = val | 1<<bp
    
    if xorval == b:
        print(res)
    else:
        if val == a:
            res += 2
        else:
            res += 1
        print(res)

