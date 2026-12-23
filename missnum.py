arr=[1,0,3,4,8]
n=len(arr)


def mis_num():
 for i in range(0,n+1):
    if i not in arr:
        return i

a=mis_num()
print(a)


# for the multiple elements


arr1=[0,1,3,4,8]
n1=len(arr1)

def mis_nums():
   nums=[]
   
   for i in range(0,max(arr1)+1):
      if i not in arr1:
         nums.append(i)
   return nums
   
b=mis_nums()
print(b)