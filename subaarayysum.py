# brute solution
arr=[-1,2,3,-6,4,-2,7]
n=len(arr)

maxi=float("-inf")

for i in range(0,n):
    total=0
    for j in range(i,n):
        total=total+arr[j]
        maxi=max(maxi,total)
print(maxi)


# optimal solution 


arr1=[-1,2,3,-6,4,-2,7]
n1=len(arr1)
total=0
for i in range(0,n):
    total=total+arr1[i]
    maxi=max(maxi,total)
    if total<0:
        total=0

print(maxi)


