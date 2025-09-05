for i in range(int(input())):
    n=int(input())
    l=[0]+list(map(int,input().split()))
    c=0
    for i in range(len(l)-1):
        if(l[i]==0 and l[i+1]!=0):
            c=c+1
    print(min(c,2))
