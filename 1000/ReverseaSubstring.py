n = int(input())
s = input()
res = []
flag = 0
for i in range(n-1):
    if s[i+1]<s[i]:
        res.append(i+1)
        res.append(i+2)
        flag = 1
        break
if flag == 0:
    print("NO")
else:
    print("YES")
    print(*res)


