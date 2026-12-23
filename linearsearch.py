arr=[1,2,4,5,6,7,8,4,4,90]

target=90
n=len(arr)

def lin_ser():
 for i in range (0,n):
    if arr[i]==target:
        return i
 return -1

a=lin_ser()
print(a)