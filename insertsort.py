nums=[1,3,4,2,6,9,7,8,10,5]
n=len(nums)

for i in range(1,n):
    key=nums[i]
    j=i-1

    while j>=0 and nums[j]>key:
        nums[j+1]=nums[j]
        j-=1

    nums[j+1]=key

print(nums)


nums2=[2,1,4,5,6,8,7,9]
n=len(nums2)

for i in range(1,n):
    key=nums2[i]
    j=i-1

    while j>=0 and nums2[j]>key:
        nums2[j+1]=nums2[j]
        j-=1

    nums2[j+1]=key
    
print(nums2)