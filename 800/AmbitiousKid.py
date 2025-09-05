n = int(input())
arr = [eval(x) for x in input().split()]
res = 1e9
for x in arr:
    res = min(res,abs(x))
print(res)
