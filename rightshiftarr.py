arr=[1,3,4,6,5,7,10]
n=len(arr)

temp=arr[n-1]
#i=0

for i in range(n-2,-1,-1):
    arr[i+1]=arr[i]


arr[0]=temp

print("Array:",arr)