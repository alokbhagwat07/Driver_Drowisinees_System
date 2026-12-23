arr=[2,3,4,3,2,6,8,9]

def recu(arr,left,right):
    if left>=right:
        return
    arr[left],arr[right]=arr[right],arr[left]
    recu(arr,left+1,right-1)

def revarr(arr):
    recu(arr,0,len(arr)-1)
    return arr
print(revarr(arr))


