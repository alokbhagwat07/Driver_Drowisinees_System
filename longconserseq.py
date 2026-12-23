# BruteForce Solution

arr=[1,2,4,5,99,98,100,101,1,2,1]
n=len(arr)
max_count=0

for i in range(0,n):
    num=arr[i]
    count=1
    while num+1 in arr:
        count+=1
        num=num+1
    max_count=max(max_count,count)
print(max_count)



# optimal solution

arr2=[1,2,4,5,99,98,100,101,1,2,1]
a=len(arr2)
my_set=set()

for i in range(0,a):
    my_set.add(arr2[i])

lar=0

for num in my_set:
    if num-1 is not my_set:
        x=num
        count=1
        while x+1 in my_set:
            count+=1
            x+=1
        lar=max(lar,count)

print(lar)
