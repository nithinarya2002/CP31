t = int(input())
for _ in range(t):
    w,h = map(int,input().split())
    arr1 = [eval(x) for x in input().split()]
    arr2 = [eval(x) for x in input().split()]
    arr3 = [eval(x) for x in input().split()]
    arr4 = [eval(x) for x in input().split()]
    b1 = max(arr1[-1]-arr1[1],arr2[-1]-arr2[1])
    b2 = max(arr3[-1]-arr3[1],arr4[-1]-arr4[1])
    res = max(b1*h,b2*w)
    print(res)