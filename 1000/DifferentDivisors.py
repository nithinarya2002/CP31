n = int(10**5)+1
prime = [True for _ in range(n)]
i = 2
while i*i<n:
    if prime[i]:
        for j in range(2*i,n,i):
            prime[j] = False
    i += 1
st = []
cnt = 0
for i in range(1,n):
    if prime[i]:
        st.append(i)
        cnt += 1

def bs(prev,d,a):
    l = 0
    h = cnt-1
    res = 1e9
    while l<=h:
        mid = (l+h)//2
        if a[mid]>prev:
            if a[mid]-prev>=d:
                res = min(res,a[mid])
                h = mid-1
            else:
                l = mid+1
        else:
            l = mid+1
    return res
                

t = int(input())
for _ in range(t):
    d = int(input())
    res = 1
    prev = 1
    for i in range(2):
        val = bs(prev,d,st)
        prev = val
        res *= val
    print(res)
