import math
t = int(input())
for _ in range(t):
    a,b = map(int,input().split())
    abc = 0
    bbc = 0
    st1 = []
    st2 = []
    for bp in range(max(1+int(math.log(b,2)),1+int(math.log(a,2)))):
        if a>>bp&1 == 1:
            abc += 1
            st1.append(bp)
        if b>>bp&1 == 1:
            bbc += 1
            st2.append(bp)
    if abc!=bbc:
        print(-1)
    else:
        flag = 0
        for i in range(1,abc):
            if st1[i]-st1[i-1]!=st2[i]-st2[i-1]:
                flag = 1
                break
        if flag == 1:
            print(-1)
        else:
            print(math.ceil(abs(st1[0]-st2[0])/3))
        



