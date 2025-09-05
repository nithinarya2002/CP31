def check(num):
    c = num
    flag = 0
    while c>0:
        rem = c%10
        c = c//10
        if rem!=0 and num%rem!=0:
            flag = 1
            break
    if flag == 0:
        return True
    return False
    
t = int(input())
for _ in range(t):
    n = int(input())
    ans = 0
    for add in range(2521):
        nval = n+add
        if check(nval):
            ans = nval
            break
    print(ans)
        
        