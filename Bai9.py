n = int(input())
j = int(input())
arr = list(map(int,input().split()))
conlai = j%(sum(arr))
ans = 0
for i in range (n):
    conlai -= arr[i]
    ans = i+1
    if conlai <= 0:
        break
print(ans)