def f(s,t,arr):
    m = len(s)
    n = len(t)
    i = m-1
    j = n-1
    while j>=0:
        while i>=0 and s[i]!=t[j]:
            if arr[ord(s[i])-65]>0:
                return False
            i -= 1
        if i>=0 and j>=0 and s[i] == t[j]:
            arr[ord(t[j])-65] -= 1
            i -= 1
            j -= 1
        else:
            return False
    return True
t = int(input())
for _ in range(t):
    s,t = input().split()
    arr = [0 for _ in range(26)]
    flag = 0
    for i,x in enumerate(t):
        arr[ord(x)-65] += 1 
    res = f(s,t,arr)
    
    # print("Hello",res)
    if(res):
        print("YES")
    else:
        print("NO")
                
