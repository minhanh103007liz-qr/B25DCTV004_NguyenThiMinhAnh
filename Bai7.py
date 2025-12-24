from math import *
n = int(input())
m = -999999
for i in range (n):
    k = list(map(int,input().split()))
    ans = gcd(k[0],k[1])
    m = max(m, ans)
print(m)


        
            