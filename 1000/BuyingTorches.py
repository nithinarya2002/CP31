import math
t = int(input())
for _ in range(t):
    x,y,k = map(int,input().split())
    ts = k*(y+1)
    x1 = math.ceil((ts-x)/(x-1))+1
    print(x1+y)