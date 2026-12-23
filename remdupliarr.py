arr=[1,2,2,3,3,4,5,6,7,8,1,2]

arr.sort()   # IMPORTANT

n=len(arr)

if n==1:
    print(1)

i=0

for j in range(1,n):
    if arr[j] != arr[i]:
        i += 1
        arr[i] = arr[j]

print("Unique count:", i+1)
print("Array:", arr[:i+1])



















arr2=[1,2,3,4,3,5,6,7,4,5]
arr2.sort()

n1=len(arr2)



if n==1:
    print(1)

i=0

for j in range(0,n1):
    if arr2[j]!=arr2[i]:
        i+=1
        arr2[i]=arr2[j]

print("Total Unique Numbers:",i+1)
print("Array:",arr2[:i+1])
