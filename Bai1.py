n=list(map(int,input().split()))
m=int(input())
a=len(n)
n.sort()
tong=0
for i in range (1,a+1):
    if i%m==0:
        tong+=n[i]
print(tong)