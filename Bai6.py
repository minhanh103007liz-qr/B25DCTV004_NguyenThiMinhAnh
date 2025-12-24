n = int(input('So luong danh gia: '))
arr = sorted(list(map(int,input().split())))
ans = 0
tansuat = [0] * (max(arr)+1)
for i in arr:
    tansuat[i] += 1
res = 0
print(arr)
for i in arr:
    if tansuat[i] >= ans:
        ans = tansuat[i]
        res = i
print(res)

