from collections import Counter

t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    freq = Counter(arr)   # O(n), very fast in C
    res = []
    ind = 0
    flag = False

    for k in freq:   # preserves insertion order in Python 3.7+
        v = freq[k]
        if v == 1:
            flag = True
            break
        # append permutation in one go
        res.append(ind + v)
        res.extend(range(ind + 1, ind + v))
        ind += v

    print(-1 if flag else " ".join(map(str, res)))

# t = int(input())
# for _ in range(t):
#     n = int(input())
#     arr = [eval(x) for x in input().split()]
#     # res = [0 for _ in range(n)]
#     res = []
#     dic = {}
#     flag = 0
#     for x in arr:
#         dic[x] = dic.get(x,0)+1
#     # print(dic)
#     ind = 0
#     for k,v in dic.items():
#         if v == 1:
#             flag = 1
#             break
#         else:
#             res.append(ind+v)
#             for i in range(v-1):
#                 res.append(ind+i+1)
#             ind += v
#     if flag == 1:
#         print(-1)
#     else:
#         print(*res)