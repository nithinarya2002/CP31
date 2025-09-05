t = int(input())
for _ in range(t):
    x,n = map(int,input().split())
    div = n//4
    rem = n%4
    if rem == 0:
        print(x)
    else:
        res = x
        if rem >= 1:
            res += (4*div + 1)*((-1)**(x+1))
        if rem >= 2:
            res += (4*div + 2)*((-1)**(x))
        if rem>=3:
            res += (4*div + 3)*((-1)**(x))
        print(int(res))
        