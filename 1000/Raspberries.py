t = int(input())
for _ in range(t):
    n,k = map(int,input().split())
    arr = [eval(x) for x in input().split()]
    flag = 0
    if k == 2:
        st = 1e9
        for x in arr:
            st = min(st,x%k)
        print(st)
    elif k == 3:
        st = 0
        flag = 0
        for x in arr:
            if x%k==0:
                flag = 1
                break
            st = max(st,x%k)
        if flag == 1:
            print(0)
        else:
            print(3-st)
    else:
        if k == 4:
            d2 = 0
            flag = 0
            st = 0
            for x in arr:
                if x%4 == 0:
                    flag = 1
                    break
                if x%2==0:
                    d2 += 1
                st = max(st,x%4)
            if flag == 1:
                print(0)
            elif d2>=2:
                print(0)
            elif d2 == 1:
                print(1)
            else:
                print(min(4-st,2))
        else:
            res = 1e9
            flag = 0
            for x in arr:
                if x%5 == 0:
                    flag = 1
                    break
                res = min(res,5-x%5)
            if flag == 1:
                print(0)
            else:
                print(res)