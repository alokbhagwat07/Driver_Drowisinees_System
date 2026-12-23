arr=[1,44,66,-98,100]
largest=arr[0]
seclargest=arr[0]

a=len(arr)

for i in range(0,a):
    if arr[i]>largest:
        largest=arr[i]
for i in range(0,a):
    if arr[i]>seclargest and arr[i]!=largest:
        seclargest=arr[i]


      
print(seclargest)


# for the first largest element in an array
arr2=[1,2,3,4,5,6,7,88]
largest1=float("-inf")
n=len(arr2)

for j in range(0,n):
    if arr2[j]>largest1:
        largest1=arr2[j]

print(largest1)







# for the seconf largest element of an array 

arr3=[2,44,66,99,33]
lar1=float("-inf")
sec2=float("-inf")

b=len(arr3)

for k in range(0,b):
    if arr3[k]>lar1:
        lar1=arr3[k]

for k in range(0,b):
    if arr3[k]>sec2 and arr3[k]!=lar1:
        sec2=arr3[k]

print(sec2) 
















