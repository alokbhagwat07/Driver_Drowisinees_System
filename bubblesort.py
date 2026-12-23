'''nums=[1,3,6,4,5,8,9]
n=len(nums)
for i in range(n-2,-1,-1):
    for j in range(0,i+1):
        if nums[j]>nums[j+1]:
         nums[j],nums[j+1]=nums[j+1],nums[j]
print(nums)'''











nums2=[1,3,4,6,5,7,8,9,10]
n=len(nums2)

for i in range(n-2,-1,-1):
    for j in range(0,i+1):
        if nums2[j]>nums2[j+1]:
            nums2[j],nums2[j+1]=nums2[j+1],nums2[j]
print(nums2)