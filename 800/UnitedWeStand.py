t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    b = []
    c = []
    arr.sort()
    if arr[0] == arr[-1]:
        print(-1)
    else:
        ind = n-1
        while ind>=0:
            if arr[ind] == arr[-1]:
                c.append(arr[ind])
            else:
                b.append(arr[ind])
            ind -= 1
        print(len(b),len(c))
        print(*b)
        print(*c)
    

        