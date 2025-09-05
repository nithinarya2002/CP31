t = int(input())
for _ in range(t):
    n = int(input())
    a = [eval(x) for x in input().split()]
    b = [eval(x) for x in input().split()]
    c = [eval(x) for x in input().split()]
    st1 = []
    st2 = []
    st3 = []
    for i in range(n):
        st1.append([a[i],i])
        st2.append([b[i],i])
        st3.append([c[i],i])
    st1.sort(reverse = True)
    st2.sort(reverse = True)
    st3.sort(reverse = True)
    res = 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if st1[i][1]!=st2[j][1] and st2[j][1]!=st3[k][1] and st3[k][1]!=st1[i][1]:
                    res = max(res,st1[i][0]+st2[j][0]+st3[k][0])
    print(res)


    