t = int(input())
for _ in range(t):
    n = int(input())
    arr = [eval(x) for x in input().split()]
    ec = 0
    oc = 0
    for x in arr:
        if x%2==1:
            oc += 1
        else:
            ec += 1
    if oc%2==0:
        print("Yes")
    else:
        print("No")