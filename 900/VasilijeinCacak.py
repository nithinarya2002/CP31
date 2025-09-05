# t = int(input())
# for _ in range(t):
#     n,k,x = map(int,input().split())
#     if k*(k+1)//2<=x and n*(n+1)//2>=x:
#         print("Yes")
#     else:
#         print("No")

for t in range(int(input())):
    n,k,x=map(int,input().split())
    print(['NO','YES'][k*(k+1)//2<=x and x<=n*k-k*(k-1)//2])

