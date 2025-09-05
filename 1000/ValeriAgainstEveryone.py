from collections import Counter
t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    dic = Counter(arr)
    flag = 0
    for k in dic:
        if dic[k]>1:
            flag = 1
            break
    if flag == 0:
        print("NO")
    else:
        print("YES")