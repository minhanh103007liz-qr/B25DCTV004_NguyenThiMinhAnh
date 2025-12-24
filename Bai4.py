n = int(input())
m = int(input())
arr = list(map(int,input().split()))
cnt = 0
sum = []
for i in range (m):
    cnt += arr[i]
sum.append(cnt)
for i in range (m,n):
    cnt += arr[i]
    cnt -= arr[i-m]
    sum.append(cnt)
print (sum)
print(max(sum)-min(sum))