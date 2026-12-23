'''n=20
i=1
while i<=n:
 if n%i==0s:
    print(i)
 i=i+1'''

n=20
result=[]
for i in range(1,n//2):
    if n%i==0:
        result.append(i)
result.append(n)
print(result)