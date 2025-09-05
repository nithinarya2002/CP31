t = int(input())
for _ in range(t):
    n = int(input())
    mn = -1
    mx = -1
    if n%6==0:
        mn = n//6
    elif n%6==4:
        mn = n//6+1
    elif n%6==2:
        mn = n//6+1
    
    if n%4==0:
        mx = n//4
    elif n%4==2:
        mx = n//4
    if n%2!=0 or n<4:
    	print(-1)
    else:
    	print(mn,mx)



    