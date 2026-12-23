nums=[5,6,7,7,5,1,1,1,4,4,5]
x=7
num_dict=dict()

for i in range(0,len(nums)):
    if nums[i] in num_dict:
        num_dict[nums[i]]+=1
    else:
        num_dict[nums[i]]=1
# print(num_dict[x])

nums1=[5,6,7,7,5,1,1,1,4,4,5]
hash_dict={}
n=len(nums1)
for i in range(0,n):
    hash_dict[nums1[i]]=hash_dict.get(nums1[i],0)+1
print(hash_dict)
