t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    arr.sort(reverse=True)
    print(*arr)