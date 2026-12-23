arr=[1,44,66,-98,100]
largest=arr[0]

a=len(arr)

for i in range(0,a):
    if arr[i]>largest:
        largest=arr[i]
      
print(largest)