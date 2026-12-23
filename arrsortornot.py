arr=[1,2,3,5,1,6,7]


def arr_check():
 n=len(arr)
 for i in range(0,n-1):
    if arr[i]>arr[i+1]:
        return False
 return True
    
print(arr_check())