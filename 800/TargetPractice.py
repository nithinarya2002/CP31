t = int(input())
for _ in range(t):
    grid = []
    for _ in range(10):
        temp = input()
        grid.append(temp)
    res = 0
    for i in range(10):
        for j in range(10):
            if grid[i][j] == 'X':
                if i==0 or i==9 or j==0 or j==9:
                    res += 1
                    # print(res,1,i,j)
                elif i==1 or i==8 or j==1 or j==8:
                    res += 2
                    # print(res,2,i,j)
                elif i==2 or i==7 or j==2 or j==7:
                    res += 3
                    # print(res,3,i,j)
                elif i==3 or i == 6 or j==3 or j==6:
                    res += 4
                    # print(res,4,i,j)
                else:
                    res += 5
                    # print(res,5,i,j)
    print(res)
