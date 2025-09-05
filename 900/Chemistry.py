t = int(input())
for _ in range(t):
    n,k = map(int,input().split())
    s = input()
    dic = {}
    for x in s:
        dic[x] = dic.get(x,0)+1
    st = []
    for key,val in dic.items():
        st.append(val)
    l = len(st)
    st.sort()
    ind = 0
    while k>0 and ind<l:
        if st[ind]%2==1:
            st[ind] -= 1
            k -= 1
        ind += 1
    if ind == l:
        print("Yes")
    else:
        cnt = 0
        for x in st:
            if x%2==1:
                cnt += 1
        if cnt<=1:
            print("Yes")
        else:
            print("No")