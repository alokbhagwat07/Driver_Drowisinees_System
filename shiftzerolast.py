arr=[1,2,0,3,4,5,8,0,9,0,88]
n=len(arr)

temp=[]

for i in range(0,n):
    if arr[i]!=0:
        temp.append(arr[i])

n2=len(temp)

for i in range(0,n2):
    arr[i]=temp[i]

for i in range(n2,n):
    arr[i]=0

print(arr)