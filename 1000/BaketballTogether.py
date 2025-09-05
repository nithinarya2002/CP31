import math
n,d = map(int,input().split())
arr = [eval(x) for x in input().split()]
arr.sort()
l = 0
h = n-1
res = 0
while l<=h:
    if arr[h]>d:
        res += 1
    else:
        temp = math.ceil(d/arr[h])
        l += temp -1
        if(d%arr[h]==0):
            l += 1
        if l<=h:
            res += 1
    h -= 1
print(res)



