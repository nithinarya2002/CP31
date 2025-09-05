t = int(input())
for _ in range(t):
    n = int(input())
    st1 = []
    st2 = []
    for i in range(n):
        m = int(input())
        arr = [eval(x) for x in input().split()]
        arr.sort()
        st1.append(arr[0])
        st2.append(arr[1])
    st1.sort()
    st2.sort()
    res = st1[0]+sum(st2[1:])
    print(res)
    