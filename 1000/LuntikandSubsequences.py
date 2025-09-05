t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    zc = arr.count(0)
    oc = arr.count(1)
    res = (2**zc)*oc
    print(res)