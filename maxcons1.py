arr=[1,0,1,1,1,0,0,1,1,1,1,0,1,1]
n=len(arr)


def con_ones(arr):
 count=0
 max_count=0


 for i in range(0,n):
    if  arr[i]==1:
        count+=1
    else:
        max_count=max(max_count,count)
        count=0
        
 return max(max_count,count)

a=con_ones(arr)
print(a)
