import math
t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    mx = max(arr)
    res = 0
    if mx == 0:
        print(0)
    else:
        for bp in range(1+int(math.log(mx,2))):
            flag = 1
            for x in arr:
                if (x>>bp)&1 == 1:
                    continue
                else:
                    flag = 0
                    break
            if flag == 1:
                res += 1<<bp
        print(res)