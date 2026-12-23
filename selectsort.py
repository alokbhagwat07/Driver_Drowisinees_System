#nums=[1,3,5,8,7,9,4,6]  # for the ascending order...

'''def sel_sort(nums):
    n=len(nums)
    for i in range(0,n):
        min_index=i
        for j in range(i+1,n):
            if nums[j]<nums[min_index]:
                min_index=j
        nums[i],nums[min_index]=nums[min_index],nums[i]
    
sel_sort(nums)
print(nums)'''

nums=[1,3,5,8,7,9,4,6]   # for the decending order...

def sel_sort(nums):
    n=len(nums)
    for i in range(0,n):
        min_index=i
        for j in range(i+1,n):
            if nums[j]>nums[min_index]:
                min_index=j
        nums[i],nums[min_index]=nums[min_index],nums[i]
    
sel_sort(nums)
print(nums)





nums2=[1,3,4,5,6,8,7,9]


def sel_sort1(nums2):
    n1=len(nums2)
    for i in range(0,n1):
        min_index1=i
        for j in range(i+1,n1):
            if nums2[j]<nums2[min_index1]:
                min_index1=j
        nums2[i],nums2[min_index1]=nums2[min_index1],nums2[i]
sel_sort1(nums2)
print(nums2)        

